# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN.ACCMLTD_CHNG_NGTV.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN(models.Model):
    """Auto-generated derivation for ACCMLTD_CHNG_NGTV."""

    @property
    @lineage(dependencies={'GRSS_CRRYNG_AMNT_INTL_RCGNTN', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.CRRYNG_AMNT'})
    def ACCMLTD_CHNG_NGTV(self):
        """
        Auto-generated from rule: R_DER_ACCMLTD_CHNG_NGTV_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_EIL.ACCMLTD_CHNG_NGTV = CASE WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.CRRYNG_AMNT > 0 AND BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN IS NOT NULL AND BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.CRRYNG_AMNT IS NOT NULL) THEN BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.CRRYNG_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        lbsrspppaca = self.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT
        lbsrspppaca_crryng_amnt = lbsrspppaca.CRRYNG_AMNT if lbsrspppaca is not None else None
        if ((self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - lbsrspppaca_crryng_amnt > 0 and self.GRSS_CRRYNG_AMNT_INTL_RCGNTN != None and lbsrspppaca_crryng_amnt != None)):
            return self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - lbsrspppaca_crryng_amnt
        else:
            return None

    class Meta:
        pass
