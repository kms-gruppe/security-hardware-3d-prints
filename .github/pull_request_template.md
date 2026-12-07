## Summary

<!-- What changed, and which design id it affects. -->

## Checklist

- [ ] CAD source updated
- [ ] STL regenerated
- [ ] Geometry validated
- [ ] Preview regenerated
- [ ] Print information (mandatory) complete: material, diameters, layer height, walls, infill, orientation, supports, brim, and estimates recomputed with `scripts/slice_models.py --write`; measured values left "not measured" unless really measured
- [ ] Bill of materials (mandatory) complete in `model.json`: printed parts, required and optional mechanical components, operating accessories listed separately (power supplies, cables, storage, or an explicit empty list), dependencies on other designs by model ID without double counting; unknown screw lengths and unconfirmed dimensions flagged as unconfirmed with a note; stated sizes recorded as nominal design recommendations, not as physically validated; README section regenerated with `scripts/check_documentation.py --update`; every item checked against the CAD and README, nothing invented
- [ ] Model metadata updated
- [ ] Documentation updated
- [ ] Changelog updated
- [ ] Licence notices preserved
- [ ] Physical validation status accurately documented
- [ ] No confidential information included

Do not include alarm credentials, serial numbers, site addresses, customer information or other sensitive installation data. Digital checks do not by themselves make a design physically tested or stable.
