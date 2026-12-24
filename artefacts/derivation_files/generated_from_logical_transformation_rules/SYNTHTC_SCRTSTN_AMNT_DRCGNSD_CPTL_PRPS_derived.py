# coding=UTF-8
"""
Auto-generated derivation for SYNTHTC_SCRTSTN.AMNT_DRCGNSD_CPTL_PRPS.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class SYNTHTC_SCRTSTN(models.Model):
    """Auto-generated derivation for AMNT_DRCGNSD_CPTL_PRPS."""

    @property
    @lineage(dependencies={'SGNFCNT_RSK_TRNSFR_INDCTR', 'theASST_PL.CRRYNG_AMNT'})
    def AMNT_DRCGNSD_CPTL_PRPS(self):
        """
        Auto-generated from rule: R_DER_AMNT_DRCGNSD_CPTL_PRPS_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_SYNTHTC_SCRTSTN_EIL.AMNT_DRCGNSD_CPTL_PRPS = CASE WHEN (BIRD_SYNTHTC_SCRTSTN_IL.SGNFCNT_RSK_TRNSFR_INDCTR = '1' AND BIRD_ASST_PL_IL.CRRYNG_AMNT IS NOT NULL) THEN BIRD_ASST_PL_IL.CRRYNG_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        asst_pl = self.theASST_PL
        asst_pl_crryng_amnt = asst_pl.CRRYNG_AMNT if asst_pl is not None else None
        if ((self.SGNFCNT_RSK_TRNSFR_INDCTR == '1' and asst_pl_crryng_amnt != None)):
            return asst_pl_crryng_amnt
        else:
            return None

    class Meta:
        pass
