# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_CLLTRL_ASSGNMNT.CLLTRL_VL_UNCPPD.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_CLLTRL_ASSGNMNT(models.Model):
    """Auto-generated derivation for CLLTRL_VL_UNCPPD."""

    @property
    @lineage(dependencies={'ALLCTD_UNSD_CLLTRL_VL', 'PRTCTN_ALLCTD_VL'})
    def CLLTRL_VL_UNCPPD(self):
        """
        Auto-generated from rule: R_DER_CLLTRL_VL_UNCPPD_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_CLLTRL_ASSGNMNT_EIL.CLLTRL_VL_UNCPPD = CASE WHEN (BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.PRTCTN_ALLCTD_VL IS NOT NULL AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.ALLCTD_UNSD_CLLTRL_VL IS NOT NULL) THEN BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.PRTCTN_ALLCTD_VL + BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.ALLCTD_UNSD_CLLTRL_VL ELSE NULL END
        """
        if ((self.PRTCTN_ALLCTD_VL != None and self.ALLCTD_UNSD_CLLTRL_VL != None)):
            return self.PRTCTN_ALLCTD_VL + self.ALLCTD_UNSD_CLLTRL_VL
        else:
            return None

    class Meta:
        pass
