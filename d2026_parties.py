from header_common import *
from header_parties import *
from module_constants import *

parties = [
  ("town_23", "Zendar", 4219938 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 0.000000),
  ("castle_49", "Deglan_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.745330),
  ("castle_50", "Tredian_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.919863),
  ("castle_51", "Saren_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.396264),
  ("castle_52", "Ryis_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.658064),
  ("castle_53", "Stamar_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 2.007130),
  ("castle_54", "Doru_Castle", 4215843 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.570797),
  ("castle_55", "Gastya_Castle", 4215843 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.101526),
  ("castle_56", "Sebula_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_57", "Turegor_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_58", "Rayeck_Castle", 4215840 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_59", "Reland_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.886924),
  ("castle_60", "Falsevor_Castle", 4215840 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_61", "Reichsin_Castle", 4215840 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 1.396264),
  ("castle_62", "Ghulassen_Castle", 4215841 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_63", "Muhnir_Castle", 4215841 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_64", "Biliya_Castle", 4215841 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_65", "Tshibtin_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 0.523599),
  ("castle_66", "Yalibe_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_67", "Uslum_Castle", 4215843 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.886924),
  ("castle_68", "Rduna_Castle", 4215841 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_69", "Aldelen_Castle", 4215838 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("castle_70", "Sekhtem_Castle", 4215841 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 4.537858),
  ("village_111", "Hrafnvik", 2114575 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 0.000000),
  ("village_112", "Vargdal", 2114584 | pf_disabled, 0, 0, "fac_neutral", 0, 0, 0, (-9999.000000, -9999.000000), [], 0.000000),
  ("main_party_heros", "{!}main_party_heros", 256, 0, 0, "fac_neutral", 0, 0, 0, (1.000000, 1.000000), [], 0.000000),
]

def modmerge(var_set):
    var_set["parties"].extend(parties)
