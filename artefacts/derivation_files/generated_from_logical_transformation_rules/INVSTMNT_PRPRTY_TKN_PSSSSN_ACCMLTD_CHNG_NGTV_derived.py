# coding=UTF-8
"""
Auto-generated derivation for INVSTMNT_PRPRTY_TKN_PSSSSN.ACCMLTD_CHNG_NGTV.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INVSTMNT_PRPRTY_TKN_PSSSSN(models.Model):
    """Auto-generated derivation for ACCMLTD_CHNG_NGTV."""

    @property
    @lineage(dependencies={'GRSS_CRRYNG_AMNT_INTL_RCGNTN', 'theNN_FNNCL_ASST.CRRYNG_AMNT'})
    def ACCMLTD_CHNG_NGTV(self):
        """
        Auto-generated from rule: R_DER_ACCMLTD_CHNG_NGTV_4
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_EIL.ACCMLTD_CHNG_NGTV = CASE WHEN (BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_NN_FNNCL_ASST_IL.CRRYNG_AMNT > 0 AND BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN IS NOT NULL AND BIRD_NN_FNNCL_ASST_IL.CRRYNG_AMNT IS NOT NULL) THEN BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.GRSS_CRRYNG_AMNT_INTL_RCGNTN - BIRD_NN_FNNCL_ASST_IL.CRRYNG_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        nn_fnncl_asst = self.theNN_FNNCL_ASST
        nn_fnncl_asst_crryng_amnt = nn_fnncl_asst.CRRYNG_AMNT if nn_fnncl_asst is not None else None
        if ((self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - nn_fnncl_asst_crryng_amnt > 0 and self.GRSS_CRRYNG_AMNT_INTL_RCGNTN != None and nn_fnncl_asst_crryng_amnt != None)):
            return self.GRSS_CRRYNG_AMNT_INTL_RCGNTN - nn_fnncl_asst_crryng_amnt
        else:
            return None

    class Meta:
        pass
