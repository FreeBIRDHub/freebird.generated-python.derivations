# coding=UTF-8
"""
Auto-generated derivation for INVSTMNT_PRPRTY_TKN_PSSSSN.TM_SNC_INTL_RCGNTN.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INVSTMNT_PRPRTY_TKN_PSSSSN(models.Model):
    """Auto-generated derivation for TM_SNC_INTL_RCGNTN."""

    @property
    @lineage(dependencies={'DT_RFRNC', 'TKN_PSSSSN_DT'})
    def TM_SNC_INTL_RCGNTN(self):
        """
        Auto-generated from rule: R_DER_TM_SNC_INTL_RCGNTN_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_EIL.TM_SNC_INTL_RCGNTN = CASE WHEN (BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.DT_RFRNC - BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.TKN_PSSSSN_DT >= 0 AND BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.DT_RFRNC - BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.TKN_PSSSSN_DT <= 730) THEN '27' WHEN (BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.DT_RFRNC - BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.TKN_PSSSSN_DT > 730 AND BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.DT_RFRNC - BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.TKN_PSSSSN_DT <= 1825) THEN '29' WHEN BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.DT_RFRNC - BIRD_INVSTMNT_PRPRTY_TKN_PSSSSN_IL.TKN_PSSSSN_DT > 1825 THEN '37' ELSE NULL END
        """
        if self.DT_RFRNC is None or self.TKN_PSSSSN_DT is None:
            return None
        days_dt_rfrnc_tkn_pssssn_dt = (self.DT_RFRNC - self.TKN_PSSSSN_DT).days
        if ((days_dt_rfrnc_tkn_pssssn_dt >= 0 and days_dt_rfrnc_tkn_pssssn_dt <= 730)):
            return '27'
        elif ((days_dt_rfrnc_tkn_pssssn_dt > 730 and days_dt_rfrnc_tkn_pssssn_dt <= 1825)):
            return '29'
        elif days_dt_rfrnc_tkn_pssssn_dt > 1825:
            return '37'
        else:
            return None

    class Meta:
        pass
