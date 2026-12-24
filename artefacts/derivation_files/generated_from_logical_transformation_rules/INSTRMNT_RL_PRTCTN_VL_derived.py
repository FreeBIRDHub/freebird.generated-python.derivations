# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.PRTCTN_VL.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for PRTCTN_VL."""

    @property
    @lineage(dependencies={'FV', 'INSTRMNT_RL_TYP', 'theINSTRMNT.INSTRMNT_TYP_PRDCT', 'theINSTRMNT.NTNL_AMNT'})
    def PRTCTN_VL(self):
        """
        Auto-generated from rule: R_DER_PRTCTN_VL_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.PRTCTN_VL = CASE WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT = '2' AND BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '39' AND BIRD_INSTRMNT_RL_IL.FV IS NOT NULL) THEN BIRD_INSTRMNT_RL_IL.FV WHEN (((BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '39' AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('12', '511', '512', '522', '51', '80', '1022', '13', '14')) OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('39', '6', '38') AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('5', '6', '7', '8', '9', '10', '380'))) AND BIRD_INSTRMNT_IL.NTNL_AMNT IS NOT NULL) THEN BIRD_INSTRMNT_IL.NTNL_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt = self.theINSTRMNT
        instrmnt_instrmnt_typ_prdct = instrmnt.INSTRMNT_TYP_PRDCT if instrmnt is not None else None
        instrmnt_ntnl_amnt = instrmnt.NTNL_AMNT if instrmnt is not None else None
        if ((instrmnt_instrmnt_typ_prdct == '2' and self.INSTRMNT_RL_TYP == '39' and self.FV != None)):
            return self.FV
        elif ((((self.INSTRMNT_RL_TYP == '39' and instrmnt_instrmnt_typ_prdct in ('12', '511', '512', '522', '51', '80', '1022', '13', '14')) or (self.INSTRMNT_RL_TYP in ('39', '6', '38') and instrmnt_instrmnt_typ_prdct in ('5', '6', '7', '8', '9', '10', '380'))) and instrmnt_ntnl_amnt != None)):
            return instrmnt_ntnl_amnt
        else:
            return None

    class Meta:
        pass
