# coding=UTF-8
"""
Auto-generated derivation for EXCHNG_TRDBL_DRVTV_PSTN_RL.ACCMLTD_CHNG_NGTV.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class EXCHNG_TRDBL_DRVTV_PSTN_RL(models.Model):
    """Auto-generated derivation for ACCMLTD_CHNG_NGTV."""

    @property
    @lineage(dependencies={'BLNC_SHT_RCGNSD_EXCHNG_TRDBL_DRVTV_ASST_PSTN_TKN_PSSSSN_TYP', 'CRRYNG_AMNT', 'GRSS_CRRYNG_AMNT_INTL_RCGNTN'})
    def ACCMLTD_CHNG_NGTV(self):
        """
        Auto-generated from rule: R_DER_ACCMLTD_CHNG_NGTV_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_EIL.ACCMLTD_CHNG_NGTV = CASE WHEN (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.BLNC_SHT_RCGNSD_EXCHNG_TRDBL_DRVTV_ASST_PSTN_TKN_PSSSSN_TYP = '13' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.CRRYNG_AMNT > 0 AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN IS NOT NULL AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.CRRYNG_AMNT IS NOT NULL) THEN BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.CRRYNG_AMNT ELSE NULL END
        """
        if ((self.BLNC_SHT_RCGNSD_EXCHNG_TRDBL_DRVTV_ASST_PSTN_TKN_PSSSSN_TYP == '13' and self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - self.CRRYNG_AMNT > 0 and self.GRSS_CRRYNG_AMNT_INTL_RCGNTN != None and self.CRRYNG_AMNT != None)):
            return self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - self.CRRYNG_AMNT
        else:
            return None

    class Meta:
        pass
