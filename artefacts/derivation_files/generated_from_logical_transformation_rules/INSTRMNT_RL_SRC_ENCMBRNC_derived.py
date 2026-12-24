# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.SRC_ENCMBRNC.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for SRC_ENCMBRNC."""

    @property
    @lineage(dependencies={'DBT_SCRTY_ISSD_IL.TYP_PRDCT', 'ENCMBRD_ASST_INDCTR', 'EXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT_IL.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP', 'INSTRMNT_RL_TYP', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.ENTTY_RL_TYP', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.theENTTY_RL.thePRTY.PRTY_TYP', 'theINSTRMNT.INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_to_theINSTRMNTs.INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_TYP', 'theINSTRMNT.INSTRMNT_TYP_PRDCT'})
    def SRC_ENCMBRNC(self):
        """
        Auto-generated from rule: R_DER_SRC_ENCMBRNC_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.SRC_ENCMBRNC = CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '8' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '36' AND BIRD_PRTY_IL.PRTY_TYP IN ('37', '38')) THEN '5' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('34', '35') AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT = '630') THEN '10' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('34', '35') AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT = '620') THEN '11' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '3' AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT IN ('651', '652', '610', '640', '650')) THEN '12' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '8' AND BIRD_INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_IL.INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_TYP = '2' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT_IL.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP = '2') THEN '6' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '8' AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('5', '6', '7', '8', '9', '10', '380')) THEN '7' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '8' AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('522', '1202', '1201')) THEN '9' WHEN BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '8' THEN '13' WHEN BIRD_INSTRMNT_RL_IL.ENCMBRD_ASST_INDCTR = '1' THEN '1' END
        """
        # Initialize fields from related tables
        dbt_scrty_issd_typ_prdct = self.theDBT_SCRTY_ISSD.TYP_PRDCT if self.theDBT_SCRTY_ISSD else None
        etdppaa_exchng_trdbl_drvtv_prtcn_arrngmnt_assgnmnt_typ = self.theEXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP if self.theEXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT else None
        instrmnt = self.theINSTRMNT
        ins_ent_rl_ass_rows = list(instrmnt.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        ins_ent_rl_ass = ins_ent_rl_ass_rows[0] if len(ins_ent_rl_ass_rows) == 1 else None
        ins_ent_rl_ass_entty_rl_typ = ins_ent_rl_ass.ENTTY_RL_TYP if ins_ent_rl_ass is not None else None
        instrmnt_instrmnt_typ_prdct = instrmnt.INSTRMNT_TYP_PRDCT if instrmnt is not None else None
        ins_prt_arr_ass_rows = list(instrmnt.INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        ins_prt_arr_ass = ins_prt_arr_ass_rows[0] if len(ins_prt_arr_ass_rows) == 1 else None
        ins_prt_arr_ass_instrmnt_prtctn_arrngmnt_assgnmnt_typ = ins_prt_arr_ass.INSTRMNT_PRTCTN_ARRNGMNT_ASSGNMNT_TYP if ins_prt_arr_ass is not None else None
        entty_rl = ins_ent_rl_ass.theENTTY_RL if ins_ent_rl_ass is not None else None
        prty = entty_rl.thePRTY if entty_rl is not None else None
        prty_prty_typ = prty.PRTY_TYP if prty is not None else None
        if ((self.INSTRMNT_RL_TYP == '8' and ins_ent_rl_ass_entty_rl_typ == '36' and prty_prty_typ in ('37', '38'))):
            return '5'
        elif ((self.INSTRMNT_RL_TYP in ('34', '35') and dbt_scrty_issd_typ_prdct == '630')):
            return '10'
        elif ((self.INSTRMNT_RL_TYP in ('34', '35') and dbt_scrty_issd_typ_prdct == '620')):
            return '11'
        elif ((self.INSTRMNT_RL_TYP == '3' and dbt_scrty_issd_typ_prdct in ('651', '652', '610', '640', '650'))):
            return '12'
        elif ((self.INSTRMNT_RL_TYP == '8' and ins_prt_arr_ass_instrmnt_prtctn_arrngmnt_assgnmnt_typ == '2' and etdppaa_exchng_trdbl_drvtv_prtcn_arrngmnt_assgnmnt_typ == '2')):
            return '6'
        elif ((self.INSTRMNT_RL_TYP == '8' and instrmnt_instrmnt_typ_prdct in ('5', '6', '7', '8', '9', '10', '380'))):
            return '7'
        elif ((self.INSTRMNT_RL_TYP == '8' and instrmnt_instrmnt_typ_prdct in ('522', '1202', '1201'))):
            return '9'
        elif self.INSTRMNT_RL_TYP == '8':
            return '13'
        elif self.ENCMBRD_ASST_INDCTR == '1':
            return '1'
        else:
            return None

    class Meta:
        pass
