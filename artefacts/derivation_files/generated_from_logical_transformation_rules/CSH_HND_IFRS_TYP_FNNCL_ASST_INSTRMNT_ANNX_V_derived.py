# coding=UTF-8
"""
Auto-generated derivation for CSH_HND_IFRS.TYP_FNNCL_ASST_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class CSH_HND_IFRS(models.Model):
    """Auto-generated derivation for TYP_FNNCL_ASST_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'HLD_SL_INDCTR'})
    def TYP_FNNCL_ASST_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_ASST_INSTRMNT_ANNX_V_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_CSH_HND_IFRS_EIL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V = CASE WHEN BIRD_CSH_HND_IFRS_IL.HLD_SL_INDCTR = '2' THEN '1111' ELSE '1118' END
        """
        if self.HLD_SL_INDCTR == '2':
            return '1111'
        else:
            return '1118'

    class Meta:
        pass
