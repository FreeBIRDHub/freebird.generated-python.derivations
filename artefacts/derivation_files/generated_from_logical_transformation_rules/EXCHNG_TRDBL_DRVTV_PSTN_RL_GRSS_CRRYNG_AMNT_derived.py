# coding=UTF-8
"""
Auto-generated derivation for EXCHNG_TRDBL_DRVTV_PSTN_RL.GRSS_CRRYNG_AMNT.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class EXCHNG_TRDBL_DRVTV_PSTN_RL(models.Model):
    """Auto-generated derivation for GRSS_CRRYNG_AMNT."""

    @property
    @lineage(dependencies={'ACCNTNG_CLSSFCTN', 'FV'})
    def GRSS_CRRYNG_AMNT(self):
        """
        Auto-generated from rule: R_DER_GRSS_CRRYNG_AMNT_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_EIL.GRSS_CRRYNG_AMNT = CASE WHEN (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.ACCNTNG_CLSSFCTN IN ('2', '3') AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.FV IS NOT NULL) THEN BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.FV ELSE NULL END
        """
        if ((self.ACCNTNG_CLSSFCTN in ('2', '3') and self.FV != None)):
            return self.FV
        else:
            return None

    class Meta:
        pass
