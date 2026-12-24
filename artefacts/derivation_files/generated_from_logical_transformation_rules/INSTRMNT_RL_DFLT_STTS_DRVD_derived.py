# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.DFLT_STTS_DRVD.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for DFLT_STTS_DRVD."""

    @property
    @lineage(dependencies={'DFLT_STTS', 'PRTY_IL.DFLT_STTS'})
    def DFLT_STTS_DRVD(self):
        """
        Auto-generated from rule: R_DER_DFLT_STTS_DRVD_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.DFLT_STTS_DRVD = CASE WHEN (BIRD_INSTRMNT_RL_IL.DFLT_STTS IN ('18', '19', '20') OR BIRD_PRTY_IL.DFLT_STTS IN ('18', '19', '20')) THEN '6' ELSE '14' END
        """
        # Initialize fields from related tables
        prty_dflt_stts = self.thePRTY.DFLT_STTS if self.thePRTY else None
        if ((self.DFLT_STTS in ('18', '19', '20') or prty_dflt_stts in ('18', '19', '20'))):
            return '6'
        else:
            return '14'

    class Meta:
        pass
