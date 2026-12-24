# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT.CMMRCL_RL_ESTT_LN_INDCTR.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT(models.Model):
    """Auto-generated derivation for CMMRCL_RL_ESTT_LN_INDCTR."""

    @property
    @lineage(dependencies={'CLLTRL_IL.CLLTRL_TYP', 'CLLTRL_RL_IL.CLLTRL_RL_TYP', 'INSTRMNT_RL_to_theINSTRMNTs.PRPS', 'INSTRMNT_TYP_PRDCT'})
    def CMMRCL_RL_ESTT_LN_INDCTR(self):
        """
        Auto-generated from rule: R_DER_CMMRCL_RL_ESTT_LN_INDCTR
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_EIL.CMMRCL_RL_ESTT_LN_INDCTR = CASE WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('1020', '1022', '1023', '51', '80') AND ((BIRD_CLLTRL_IL.CLLTRL_TYP = '10' AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1') OR BIRD_INSTRMNT_RL_IL.PRPS = '13')) THEN '1' WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('1020', '1022', '1023', '51', '80') AND ((BIRD_CLLTRL_IL.CLLTRL_TYP <> '10' AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1') AND BIRD_INSTRMNT_RL_IL.PRPS <> '13')) THEN '2' ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt_rl_rows = list(self.INSTRMNT_RL_to_theINSTRMNTs.all()[:2])
        instrmnt_rl = instrmnt_rl_rows[0] if len(instrmnt_rl_rows) == 1 else None
        instrmnt_rl_prps = instrmnt_rl.PRPS if instrmnt_rl is not None else None
        holds_1 = False
        holds_2 = False
        for ins_cll_ass in list(self.INSTRMNT_CLLTRL_ASSGNMNT_to_theINSTRMNTs.all()) or [None]:
            clltrl_rl = ins_cll_ass.theCLLTRL_RL if ins_cll_ass is not None else None
            clltrl = clltrl_rl.theCLLTRL if clltrl_rl is not None else None
            clltrl_clltrl_typ = clltrl.CLLTRL_TYP if clltrl is not None else None
            clltrl_rl_clltrl_rl_typ = clltrl_rl.CLLTRL_RL_TYP if clltrl_rl is not None else None
            if ((self.INSTRMNT_TYP_PRDCT in ('1020', '1022', '1023', '51', '80') and ((clltrl_clltrl_typ == '10' and clltrl_rl_clltrl_rl_typ == '1') or instrmnt_rl_prps == '13'))):
                holds_1 = True
            if ((self.INSTRMNT_TYP_PRDCT in ('1020', '1022', '1023', '51', '80') and ((clltrl_clltrl_typ != '10' and clltrl_rl_clltrl_rl_typ == '1') and instrmnt_rl_prps != '13'))):
                holds_2 = True
        if holds_1:
            return '1'
        elif holds_2:
            return '2'
        else:
            return None

    class Meta:
        pass
