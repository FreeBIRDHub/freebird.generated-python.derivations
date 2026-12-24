# coding=UTF-8
"""
Auto-generated derivation for PRTY.OBSRVD_AGNT_INDCTR_ANCRDT_RPRTNG.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class PRTY(models.Model):
    """Auto-generated derivation for OBSRVD_AGNT_INDCTR_ANCRDT_RPRTNG."""

    @property
    @lineage(dependencies={'CNTRY_CD', 'GRP_IL.GRP_TYP', 'INTRNL_GRP_RL_IL.GRP_RL_TYP', 'PRTY_TYP'})
    def OBSRVD_AGNT_INDCTR_ANCRDT_RPRTNG(self):
        """
        Auto-generated from rule: R_DER_OBSRVD_AGNT_INDCTR_ANCRDT_RPRTNG
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_PRTY_EIL.OBSRVD_AGNT_INDCTR_ANCRDT_RPRTNG = CASE WHEN ((BIRD_PRTY_IL.PRTY_TYP = 'S122_A' AND BIRD_PRTY_IL.CNTRY_CD IN ('AT', 'BE', 'BG', 'HR', 'CY', 'EE', 'FI', 'FR', 'DE', 'GR', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PT', 'SK', 'SI', 'ES') AND BIRD_GRP_IL.GRP_TYP = '18' AND BIRD_INTRNL_GRP_RL_IL.GRP_RL_TYP = '1') OR (BIRD_PRTY_IL.PRTY_TYP = '26' AND BIRD_GRP_IL.GRP_TYP = '17' AND (BIRD_PRTY_IL.PRTY_TYP = 'S122_A' AND BIRD_PRTY_IL.CNTRY_CD IN ('AT', 'BE', 'BG', 'HR', 'CY', 'EE', 'FI', 'FR', 'DE', 'GR', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PT', 'SK', 'SI', 'ES') AND BIRD_GRP_IL.GRP_TYP = '18' AND BIRD_INTRNL_GRP_RL_IL.GRP_RL_TYP = '1'))) THEN '1' ELSE '2' END
        """
        # Initialize fields from related tables
        grp_grp_typ = self.theGRP.GRP_TYP if self.theGRP else None
        intrnl_grp_rl_grp_rl_typ = self.theINTRNL_GRP_RL.GRP_RL_TYP if self.theINTRNL_GRP_RL else None
        if (((self.PRTY_TYP == 'S122_A' and self.CNTRY_CD in ('AT', 'BE', 'BG', 'HR', 'CY', 'EE', 'FI', 'FR', 'DE', 'GR', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PT', 'SK', 'SI', 'ES') and grp_grp_typ == '18' and intrnl_grp_rl_grp_rl_typ == '1') or (self.PRTY_TYP == '26' and grp_grp_typ == '17' and (self.PRTY_TYP == 'S122_A' and self.CNTRY_CD in ('AT', 'BE', 'BG', 'HR', 'CY', 'EE', 'FI', 'FR', 'DE', 'GR', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PT', 'SK', 'SI', 'ES') and grp_grp_typ == '18' and intrnl_grp_rl_grp_rl_typ == '1')))):
            return '1'
        else:
            return '2'

    class Meta:
        pass
