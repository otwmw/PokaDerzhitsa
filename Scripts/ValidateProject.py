import unreal
import json
from pathlib import Path
root = Path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())).resolve()
report = {'project': str(root), 'loaded': [], 'errors': [], 'blueprints_compiled': [], 'pie_tested': False}
registry = unreal.AssetRegistryHelpers.get_asset_registry()
registry.search_all_assets(synchronous_search=True)
manifest = json.loads((root / 'MigrationReports/migration_manifest.json').read_text(encoding='utf-8-sig'))
for row in manifest['files']:
    rel = Path(row['relative'].replace(chr(92), '/'))
    if rel.suffix.lower() not in ('.uasset', '.umap'):
        continue
    path = '/Game/' + rel.with_suffix('').as_posix()
    data = registry.get_asset_by_object_path(unreal.SoftObjectPath(path + '.' + rel.stem))
    if data.is_valid() and str(data.asset_class_path.asset_name) == 'ObjectRedirector':
        continue
    if rel.suffix.lower() == '.umap':
        continue
    try:
        obj = unreal.EditorAssetLibrary.load_asset(path)
        if obj is None:
            raise RuntimeError('load returned None')
        report['loaded'].append(path)
    except Exception as exc:
        report['errors'].append({'path': path, 'error': str(exc)})
for name in ['BP_Character', 'BP_TileBasic', 'BP_Controller', 'BP_GameMode']:
    try:
        bp = unreal.EditorAssetLibrary.load_asset('/Game/BluePrints/' + name)
        if bp is None:
            raise RuntimeError('Blueprint not found')
        unreal.BlueprintEditorLibrary.compile_blueprint(bp)
        report['blueprints_compiled'].append(name)
    except Exception as exc:
        report['errors'].append({'path': name, 'error': str(exc)})
report['status'] = 'completed' if not report['errors'] else 'errors'
(root / 'MigrationReports/engine_validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
unreal.log('POKA_VALIDATION_FINISHED ' + report['status'])
