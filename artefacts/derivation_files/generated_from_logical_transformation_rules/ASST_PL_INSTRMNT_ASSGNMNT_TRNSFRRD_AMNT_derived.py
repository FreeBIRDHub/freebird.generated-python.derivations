# coding=UTF-8
"""
Auto-generated derivation for ASST_PL_INSTRMNT_ASSGNMNT.TRNSFRRD_AMNT.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class ASST_PL_INSTRMNT_ASSGNMNT(models.Model):
    """Auto-generated derivation for TRNSFRRD_AMNT."""

    @property
    @lineage(dependencies={'PRCNTG_TRNSFRRD', 'theINSTRMNT.NMNL_AMNT'})
    def TRNSFRRD_AMNT(self):
        """
        Auto-generated from rule: R_DER_TRNSFRRD_AMNT
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_ASST_PL_INSTRMNT_ASSGNMNT_EIL.TRNSFRRD_AMNT = CASE WHEN (BIRD_INSTRMNT_IL.NMNL_AMNT IS NOT NULL AND BIRD_ASST_PL_INSTRMNT_ASSGNMNT_IL.PRCNTG_TRNSFRRD IS NOT NULL) THEN BIRD_INSTRMNT_IL.NMNL_AMNT * BIRD_ASST_PL_INSTRMNT_ASSGNMNT_IL.PRCNTG_TRNSFRRD ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt = self.theINSTRMNT
        instrmnt_nmnl_amnt = instrmnt.NMNL_AMNT if instrmnt is not None else None
        if ((instrmnt_nmnl_amnt != None and self.PRCNTG_TRNSFRRD != None)):
            return instrmnt_nmnl_amnt * self.PRCNTG_TRNSFRRD
        else:
            return None

    class Meta:
        pass
