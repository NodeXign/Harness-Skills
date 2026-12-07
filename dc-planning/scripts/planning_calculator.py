"""Unit-explicit concept arithmetic; no compliance or engineering certification."""
import argparse
import json
import math


def positive(value):
    x = float(value)
    if not math.isfinite(x) or x <= 0:
        raise argparse.ArgumentTypeError('must be finite and positive')
    return x


def ratio(value):
    x = positive(value)
    if x > 1:
        raise argparse.ArgumentTypeError('must be a fraction in (0, 1]')
    return x


def nonnegative(value):
    x = float(value)
    if not math.isfinite(x) or x < 0:
        raise argparse.ArgumentTypeError('must be finite and nonnegative')
    return x


def floors(value):
    x = positive(value)
    if x < 1:
        raise argparse.ArgumentTypeError('effective floors must be at least 1')
    return x


def land(it_mw, rack_kw, white_m2_per_rack, white_ratio, effective_floors,
         power_ha, cooling_ha, access_ha, buffer_ha, other_ha):
    racks = math.ceil(it_mw * 1000 / rack_kw)
    white = racks * white_m2_per_rack
    floor = white / white_ratio
    footprint = floor / effective_floors
    site = footprint + 10000 * (power_ha + cooling_ha + access_ha + buffer_ha + other_ha)
    return dict(rack_count=racks, rack_capacity_mw=racks*rack_kw/1000,
                white_m2=white, building_floor_m2=floor, building_footprint_m2=footprint,
                site_m2=site, site_ha=site/10000, footprint_multiplier=site/footprint,
                white_kw_m2=it_mw*1000/white, footprint_kw_m2=it_mw*1000/footprint,
                site_mw_ha=it_mw*10000/site)


def buffer(inner_ha, width_length_ratio, offset_m):
    width = math.sqrt(inner_ha * 10000 * width_length_ratio)
    length = inner_ha * 10000 / width
    ring = 2 * offset_m * (width + length) + 4 * offset_m**2
    return dict(inner_width_m=width, inner_length_m=length,
                ring_ha=ring/10000, outer_ha=inner_ha+ring/10000,
                geometry='RECTANGLE_ALL_FOUR_SIDES_SQUARE_CORNERS_NOT_PARCEL_COMPLIANCE')


def capacity(area_ha, far, nta_ratio, density_kw_m2):
    gfa = area_ha * 10000 * far
    nta = gfa * nta_ratio
    return dict(gfa_m2=gfa, nta_m2=nta, it_mw=nta*density_kw_m2/1000)


def cooling(it_mw, thermal_factor, kw_per_tr, auxiliary_factor):
    q = it_mw * thermal_factor
    tr = q * 1000 / 3.51685284
    chiller = tr * kw_per_tr / 1000
    return dict(thermal_mwc=q, refrigeration_tr=tr, chiller_mwe=chiller,
                cooling_mwe=chiller*auxiliary_factor)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='mode', required=True)
    c = sub.add_parser('capacity')
    for key in ['area-ha', 'far', 'density-kw-m2']:
        c.add_argument('--'+key, type=positive, required=True)
    c.add_argument('--nta-ratio', type=ratio, required=True)
    q = sub.add_parser('cooling')
    for key in ['it-mw', 'thermal-factor', 'kw-per-tr', 'auxiliary-factor']:
        q.add_argument('--'+key, type=positive, required=True)
    l = sub.add_parser('land', help='Disjoint land budget; all coefficients are explicit assumptions')
    for key in ['it-mw', 'rack-kw', 'white-m2-per-rack']:
        l.add_argument('--'+key, type=positive, required=True)
    l.add_argument('--white-ratio', type=ratio, required=True)
    l.add_argument('--effective-floors', type=floors, required=True)
    for key in ['power-ha', 'cooling-ha', 'access-ha', 'buffer-ha', 'other-ha']:
        l.add_argument('--'+key, type=nonnegative, required=True)
    b = sub.add_parser('buffer', help='Rectangular outward offset; not a statutory setback solver')
    b.add_argument('--inner-ha', type=positive, required=True)
    b.add_argument('--width-length-ratio', type=ratio, required=True)
    b.add_argument('--offset-m', type=nonnegative, required=True)
    args = vars(p.parse_args())
    mode = args.pop('mode')
    result = {'capacity': capacity, 'cooling': cooling, 'land': land, 'buffer': buffer}[mode](**args)
    print(json.dumps(dict(status='CONCEPT_ASSUMPTIONS_NOT_DESIGN', inputs=args,
                          results=result), indent=2))


if __name__ == '__main__':
    main()
