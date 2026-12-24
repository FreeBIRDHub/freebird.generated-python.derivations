# coding=UTF-8
"""
Auto-generated derivation for LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.SHRT_PSTN_ACCNTNG_CLSSFCTN.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN(models.Model):
    """Auto-generated derivation for SHRT_PSTN_ACCNTNG_CLSSFCTN."""

    @property
    @lineage(dependencies={'LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP'})
    def SHRT_PSTN_ACCNTNG_CLSSFCTN(self):
        """
        Auto-generated from rule: R_DER_SHRT_PSTN_ACCNTNG_CLSSFCTN
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_EIL.SHRT_PSTN_ACCNTNG_CLSSFCTN = CASE WHEN BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '6' THEN '3' WHEN BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '5' THEN '2' ELSE NULL END
        """
        if self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '6':
            return '3'
        elif self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '5':
            return '2'
        else:
            return None

    class Meta:
        pass
