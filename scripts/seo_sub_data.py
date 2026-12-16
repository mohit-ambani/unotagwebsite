"""Sub-industry channel guides injected by seo_meta.py (one dict per page)."""
from seo_sub_auto import SUBS as _A
from seo_sub_elec import SUBS as _E
from seo_sub_fmcg import SUBS as _F

SUBS = {**_A, **_E, **_F}
