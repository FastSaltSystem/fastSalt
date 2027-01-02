"""Assemble the site side of the storage interface for both gallery layouts."""
from site_collections import LEGACY_SITE, SITE, append_groups

STORAGE = ('Silo | west side and base', 'Coolant preparation | shared wall',
           'TK-401 | removable outer jacket', 'TK-401 | top services',
           'TK-401 | floor connections', 'Silo | removable walls', 'Silo | roof')


def site_with_storage(src, *, historical=False):
    """Return the open site and two exterior groups. Omit inventory and study views."""
    if historical:
        site = append_groups(src/'sg-gallery-counterflow/WISTR-gallery-counterflow.blend', LEGACY_SITE)
        north = site[2]
        for obj in list(north.objects):
            if obj.name.startswith(('site.coolant_', 'site.control_annex.')):
                north.objects.unlink(obj)
    else:
        site = append_groups(src/'reactor-site/WISTR-reactor-site-full.blend', SITE)
    unit = append_groups(src/'coolant-storage-standalone/WISTR-coolant-storage-full.blend', STORAGE)
    return site[:-1] + unit[:-1], [site[-1], unit[-1]]
