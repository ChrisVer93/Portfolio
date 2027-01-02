"""Project Studio's E-core packing to MAS Cartesian coil geometry."""
import hashlib
import json
from collections import Counter
from itertools import groupby  #: Split the ordered CAD paths into source sections and packed radial rows.
from .builder import build  #: Construct a spatial geometry reference for either supported input dimension.
from .turn_cad import turn_plan  #: Use the same rounded path coordinates and lengths as checked turn CAD.


def coil_geometry(source, functional):
    """Return native coil arrays and the transform back to Studio coordinates."""
    if source['family'] != 'e_core':
        raise ValueError('MAS coil geometry currently requires a rectangular E-core')
    spatial = dict(source, mode='3d')
    spatial['packing'] = dict(source['packing'], representation='blocks')
    plan = turn_plan(build(spatial)['project'])
    core = {region['id']: region for region in plan['project']['regions']}
    main = core['limb_1_0']
    origin_x = (main['x0'] + main['x1']) / 2
    origin_z = (core['bottom_yoke']['z1'] + core['top_yoke']['z0']) / 2
    sources = {winding['id']: winding for winding in plan['project']['windings']}
    total_turns = {winding['name']: winding['numberTurns'] for winding in functional}
    sections, layers, turns, limb_links = [], [], [], []
    studio_association = {'sections': [], 'layers': [], 'turns': []}

    for section_id, section_turns in groupby(plan['turns'], key=lambda turn: turn['layer_id']):
        packed = list(section_turns)
        first = packed[0]
        winding = first['series_group']
        cx, _, _ = first['centre_m']
        limb_right = cx + first['limb_width_m'] / 2
        window = first['source_window_m']
        build_width = sources[first['source_id']]['display_build_m']
        centre = window['x1']
        section_height = window['z1'] - window['z0']
        studio_association['sections'].append({'studio_layer_id': section_id, 'studio_source_id': first['source_id'], 'electrical_winding_id': first['electrical_winding_id'], 'series_group': first['series_group'], 'limb': first['limb'], 'turn_count': len(packed)})
        sections.append({
            'name': section_id,
            'type': 'conduction',
            'layersOrientation': 'overlapping',
            'partialWindings': [{'winding': winding, 'parallelsProportion': [len(packed) / total_turns[winding]]}],
            'dimensions': [build_width, section_height],
            'coordinates': [centre - origin_x, (window['z0'] + window['z1']) / 2 - origin_z],
            'coordinateSystem': 'cartesian',
        })
        limb_links.append({'section': section_id, 'studio_limb': first['limb']})
        for row, row_turns in groupby(packed, key=lambda turn: turn['radial_row']):
            members = list(row_turns)
            layer_id = section_id + ':row:' + str(row + 1)
            insulation = first['insulation_per_side_m']
            width = first['width_m'] + 2 * insulation
            height = first['height_m'] + 2 * insulation
            radial = limb_right + members[0]['path_offset_m'] - origin_x
            lower = members[0]['centre_m'][2] - origin_z
            upper = members[-1]['centre_m'][2] - origin_z
            studio_association['layers'].append({'studio_layer_id': layer_id, 'studio_section_id': section_id, 'studio_source_id': first['source_id'], 'electrical_winding_id': first['electrical_winding_id'], 'series_group': first['series_group'], 'limb': first['limb'], 'turn_count': len(members)})
            layers.append({
                'name': layer_id,
                'section': section_id,
                'type': 'conduction',
                'orientation': 'contiguous',
                'partialWindings': [{'winding': winding, 'parallelsProportion': [len(members) / total_turns[winding]]}],
                'dimensions': [width, upper - lower + height],
                'coordinates': [radial, (upper + lower) / 2],
                'coordinateSystem': 'cartesian',
            })
            for turn in members:
                studio_association['turns'].append({'studio_turn_id': turn['id'], 'studio_layer_id': layer_id, 'studio_source_id': turn['source_id'], 'electrical_winding_id': turn['electrical_winding_id'], 'series_group': turn['series_group'], 'limb': turn['limb'], 'turn_in_section': turn['turn_in_section']})
                turns.append({
                    'name': turn['id'],
                    'winding': winding,
                    'section': section_id,
                    'layer': layer_id,
                    'parallel': 0,
                    'orientation': 'counterClockwise',
                    'length': turn['path_length_m'],
                    'dimensions': [width, height],
                    'coordinates': [radial, turn['centre_m'][2] - origin_z],
                    'crossSectionalShape': turn['profile'],
                    'coordinateSystem': 'cartesian',
                })
    return {
        'sectionsDescription': sections,
        'layersDescription': layers,
        'turnsDescription': turns,
    }, {
        'studio_spatial_origin_xz_m': [origin_x, origin_z],
        'coordinate_convention': 'Right-side turn centres in the Studio X/Z plane, relative to the main column and window mid-height',
        'section_limbs': limb_links,
        'scope': 'Rounded closed CAD paths with explicit source/layer/turn association. No winding-window index, bobbin fit, leads, or finite-conductor field claim.',
    }

def consume_geometry(mapping, functional):
    """Check exact MAS layer/turn consumption without solving a circuit or field."""
    association=mapping.get('studio_association')
    if not isinstance(association,dict) or association.get('format')!='magnetics-studio.mas-field-association/1':
        raise ValueError('MAS geometry is missing the Studio association map')
    sections=association.get('sections',[]);layers=association.get('layers',[]);turns=association.get('turns',[])
    section_ids={item['studio_layer_id'] for item in sections}
    layer_ids={item['studio_layer_id'] for item in layers}
    turn_ids=[item['studio_turn_id'] for item in turns]
    if {item.get('name') for item in mapping.get('sectionsDescription',[])} != section_ids: raise ValueError('MAS section arrays are detached from Studio association')
    if {item.get('name') for item in mapping.get('layersDescription',[])} != layer_ids: raise ValueError('MAS layer arrays are detached from Studio association')
    if {item.get('name') for item in mapping.get('turnsDescription',[])} != set(turn_ids): raise ValueError('MAS turn arrays are detached from Studio association')
    if len(turn_ids)!=len(set(turn_ids)):
        raise ValueError('MAS geometry contains duplicate Studio turn IDs')
    if any(item['studio_section_id'] not in section_ids for item in layers):
        raise ValueError('MAS geometry layer is detached from its Studio section')
    if any(item['studio_layer_id'] not in layer_ids for item in turns):
        raise ValueError('MAS geometry turn is detached from its Studio layer')
    actual=Counter(item['series_group'] for item in turns)
    declared=Counter(item['name'] for item in functional)
    if actual != declared:
        raise ValueError('MAS geometry turn conservation differs from declared winding turns')
    by_layer=Counter(item['studio_layer_id'] for item in turns)
    if any(by_layer[item['studio_layer_id']]!=item['turn_count'] for item in layers):
        raise ValueError('MAS geometry layer turn count is inconsistent')
    if any(sum(item['turn_count'] for item in layers if item['studio_section_id']==section['studio_layer_id']) != section['turn_count'] for section in sections):
        raise ValueError('MAS geometry section turn count is inconsistent')
    digest=hashlib.sha256(json.dumps(association,sort_keys=True,separators=(',',':'),allow_nan=False).encode('utf-8')).hexdigest()
    return {'format':'magnetics-studio.mas-consumption/1','association_sha256':digest,'sections':len(sections),'layers':len(layers),'turns':len(turns),'turns_by_series_group':dict(actual),'turn_conservation_ok':True,'limitations':['Consumption is an internal association/conservation guard, not native PyOpenMagnetics geometry consumption','No finite copper, circuit topology, resistance, impedance, AC loss, or field solve is created']}

def consume_geometry(mapping, functional):
    """Check exact MAS layer/turn consumption without solving a circuit or field."""
    association=mapping.get('studio_association')
    if not isinstance(association,dict) or association.get('format')!='magnetics-studio.mas-field-association/1':
        raise ValueError('MAS geometry is missing the Studio association map')
    sections=association.get('sections',[]);layers=association.get('layers',[]);turns=association.get('turns',[])
    section_ids={item['studio_layer_id'] for item in sections}
    layer_ids={item['studio_layer_id'] for item in layers}
    turn_ids=[item['studio_turn_id'] for item in turns]
    if len(turn_ids)!=len(set(turn_ids)):
        raise ValueError('MAS geometry contains duplicate Studio turn IDs')
    if any(item['studio_section_id'] not in section_ids for item in layers):
        raise ValueError('MAS geometry layer is detached from its Studio section')
    if any(item['studio_layer_id'] not in layer_ids for item in turns):
        raise ValueError('MAS geometry turn is detached from its Studio layer')
    actual=Counter(item['series_group'] for item in turns)
    declared=Counter(item['name'] for item in functional)
    if actual != declared:
        raise ValueError('MAS geometry turn conservation differs from declared winding turns')
    by_layer=Counter(item['studio_layer_id'] for item in turns)
    if any(by_layer[item['studio_layer_id']]!=item['turn_count'] for item in layers):
        raise ValueError('MAS geometry layer turn count is inconsistent')
    return {'format':'magnetics-studio.mas-consumption/1','sections':len(sections),'layers':len(layers),'turns':len(turns),'turns_by_series_group':dict(actual),'turn_conservation_ok':True,'limitations':['Consumption is an internal association/conservation guard, not native PyOpenMagnetics geometry consumption','No finite copper, circuit topology, resistance, impedance, AC loss, or field solve is created']}
