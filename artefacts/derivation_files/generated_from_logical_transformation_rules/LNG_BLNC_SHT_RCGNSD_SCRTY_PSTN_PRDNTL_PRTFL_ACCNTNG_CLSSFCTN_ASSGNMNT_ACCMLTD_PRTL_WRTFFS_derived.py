# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.ACCMLTD_PRTL_WRTFFS.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT(models.Model):
    """Auto-generated derivation for ACCMLTD_PRTL_WRTFFS."""

    @property
    @lineage(dependencies={'ACCMLTD_WRTFFS', 'CRRYNG_AMNT'})
    def ACCMLTD_PRTL_WRTFFS(self):
        """
        Auto-generated from rule: R_DER_ACCMLTD_PRTL_WRTFFS
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_EIL.ACCMLTD_PRTL_WRTFFS = CASE WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.CRRYNG_AMNT <> 0 AND BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.ACCMLTD_WRTFFS IS NOT NULL) THEN BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.ACCMLTD_WRTFFS ELSE NULL END
        """
        if ((self.CRRYNG_AMNT != 0 and self.ACCMLTD_WRTFFS != None)):
            return self.ACCMLTD_WRTFFS
        else:
            return None

    class Meta:
        pass
