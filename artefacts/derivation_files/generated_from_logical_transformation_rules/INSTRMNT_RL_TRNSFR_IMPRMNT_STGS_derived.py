# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.TRNSFR_IMPRMNT_STGS.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for TRNSFR_IMPRMNT_STGS."""

    @property
    @lineage(dependencies={'IMPRMNT_STTS', 'INTL_IMPRMNT_STTS'})
    def TRNSFR_IMPRMNT_STGS(self):
        """
        Auto-generated from rule: R_DER_TRNSFR_IMPRMNT_STGS_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.TRNSFR_IMPRMNT_STGS = CASE WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '23' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '24') THEN '3' WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '23' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '25') THEN '5' WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '24' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '23') THEN '1' WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '24' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '25') THEN '6' WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '25' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '23') THEN '2' WHEN (BIRD_INSTRMNT_RL_IL.INTL_IMPRMNT_STTS = '25' AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '24') THEN '4' ELSE NULL END
        """
        if ((self.INTL_IMPRMNT_STTS == '23' and self.IMPRMNT_STTS == '24')):
            return '3'
        elif ((self.INTL_IMPRMNT_STTS == '23' and self.IMPRMNT_STTS == '25')):
            return '5'
        elif ((self.INTL_IMPRMNT_STTS == '24' and self.IMPRMNT_STTS == '23')):
            return '1'
        elif ((self.INTL_IMPRMNT_STTS == '24' and self.IMPRMNT_STTS == '25')):
            return '6'
        elif ((self.INTL_IMPRMNT_STTS == '25' and self.IMPRMNT_STTS == '23')):
            return '2'
        elif ((self.INTL_IMPRMNT_STTS == '25' and self.IMPRMNT_STTS == '24')):
            return '4'
        else:
            return None

    class Meta:
        pass
