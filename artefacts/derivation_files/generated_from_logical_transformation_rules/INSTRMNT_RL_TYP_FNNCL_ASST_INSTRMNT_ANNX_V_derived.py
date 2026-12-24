# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for TYP_FNNCL_ASST_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'HLD_SL_INDCTR', 'INSTRMNT_RL_TYP', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.ENTTY_RL_TYP', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.MN_DBTR_INDCTR', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.MN_DPST_TKNG_CRPRTN_INDCTR', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.MN_LSS_INDCTR', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.PRTY_ID', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.RPRTNG_AGNT_ID', 'theINSTRMNT.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.theENTTY_RL.thePRTY.INSTTTNL_SCTR', 'theINSTRMNT.INSTRMNT_TYP_PRDCT', 'theINSTRMNT.OTC_DRVTV_HDG_to_theINSTRMNTs.ACCNTNG_HDG_INDCTR', 'theINSTRMNT.RPYMNT_RGHTS'})
    def TYP_FNNCL_ASST_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_ASST_INSTRMNT_ANNX_V_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V = CASE WHEN (((BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('1020', '1022', '1023', '120', '130', '140', '162', '163', '51') AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '28' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.MN_DBTR_INDCTR = '1') OR (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT = '80' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '19' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.MN_LSS_INDCTR = '1') OR (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('511', '512', '522', '1202') AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '27' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.MN_DPST_TKNG_CRPRTN_INDCTR = '1')) AND (BIRD_PRTY_IL.INSTTTNL_SCTR NOT IN ('S121', 'S122_A') OR (BIRD_PRTY_IL.INSTTTNL_SCTR IN ('S121', 'S122_A') AND BIRD_INSTRMNT_IL.RPYMNT_RGHTS = '2'))) THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '34' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1117' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN (((BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('511', '512', '522', '1202') AND BIRD_INSTRMNT_IL.RPYMNT_RGHTS = '1') OR BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT = '1201') AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '27' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.MN_DPST_TKNG_CRPRTN_INDCTR = '1' AND BIRD_PRTY_IL.INSTTTNL_SCTR = 'S121') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '34' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1112' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('511', '512', '522', '1202') AND BIRD_INSTRMNT_IL.RPYMNT_RGHTS = '1' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '27' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.MN_DPST_TKNG_CRPRTN_INDCTR = '1' AND BIRD_PRTY_IL.INSTTTNL_SCTR = 'S122_A') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '34' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1113' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT = '2' THEN CASE WHEN ((BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '34' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '8' AND BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.PRTY_ID <> BIRD_INSTRMNT_ENTTY_RL_ASSGNMNT_IL.RPRTNG_AGNT_ID) OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1115' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('10', '380', '5', '6', '7', '8', '9') AND BIRD_OTC_DRVTV_HDG_IL.ACCNTNG_HDG_INDCTR = '2') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('34', '102') OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1114' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('10', '380', '5', '6', '7', '8', '9') AND BIRD_OTC_DRVTV_HDG_IL.ACCNTNG_HDG_INDCTR = '1') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '34' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1119' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '35' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt = self.theINSTRMNT
        ins_ent_rl_ass_rows = list(instrmnt.INSTRMNT_ENTTY_RL_ASSGNMNT_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        ins_ent_rl_ass = ins_ent_rl_ass_rows[0] if len(ins_ent_rl_ass_rows) == 1 else None
        ins_ent_rl_ass_entty_rl_typ = ins_ent_rl_ass.ENTTY_RL_TYP if ins_ent_rl_ass is not None else None
        ins_ent_rl_ass_mn_dbtr_indctr = ins_ent_rl_ass.MN_DBTR_INDCTR if ins_ent_rl_ass is not None else None
        ins_ent_rl_ass_mn_dpst_tkng_crprtn_indctr = ins_ent_rl_ass.MN_DPST_TKNG_CRPRTN_INDCTR if ins_ent_rl_ass is not None else None
        ins_ent_rl_ass_mn_lss_indctr = ins_ent_rl_ass.MN_LSS_INDCTR if ins_ent_rl_ass is not None else None
        ins_ent_rl_ass_prty_id = ins_ent_rl_ass.PRTY_ID if ins_ent_rl_ass is not None else None
        ins_ent_rl_ass_rprtng_agnt_id = ins_ent_rl_ass.RPRTNG_AGNT_ID if ins_ent_rl_ass is not None else None
        instrmnt_instrmnt_typ_prdct = instrmnt.INSTRMNT_TYP_PRDCT if instrmnt is not None else None
        instrmnt_rpymnt_rghts = instrmnt.RPYMNT_RGHTS if instrmnt is not None else None
        otc_drvtv_hdg_rows = list(instrmnt.OTC_DRVTV_HDG_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        otc_drvtv_hdg = otc_drvtv_hdg_rows[0] if len(otc_drvtv_hdg_rows) == 1 else None
        otc_drvtv_hdg_accntng_hdg_indctr = otc_drvtv_hdg.ACCNTNG_HDG_INDCTR if otc_drvtv_hdg is not None else None
        entty_rl = ins_ent_rl_ass.theENTTY_RL if ins_ent_rl_ass is not None else None
        prty = entty_rl.thePRTY if entty_rl is not None else None
        prty_instttnl_sctr = prty.INSTTTNL_SCTR if prty is not None else None
        if ((((instrmnt_instrmnt_typ_prdct in ('1020', '1022', '1023', '120', '130', '140', '162', '163', '51') and ins_ent_rl_ass_entty_rl_typ == '28' and ins_ent_rl_ass_mn_dbtr_indctr == '1') or (instrmnt_instrmnt_typ_prdct == '80' and ins_ent_rl_ass_entty_rl_typ == '19' and ins_ent_rl_ass_mn_lss_indctr == '1') or (instrmnt_instrmnt_typ_prdct in ('511', '512', '522', '1202') and ins_ent_rl_ass_entty_rl_typ == '27' and ins_ent_rl_ass_mn_dpst_tkng_crprtn_indctr == '1')) and (prty_instttnl_sctr not in ('S121', 'S122_A') or (prty_instttnl_sctr in ('S121', 'S122_A') and instrmnt_rpymnt_rghts == '2')))):
                if ((self.INSTRMNT_RL_TYP == '34' or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1117'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif ((((instrmnt_instrmnt_typ_prdct in ('511', '512', '522', '1202') and instrmnt_rpymnt_rghts == '1') or instrmnt_instrmnt_typ_prdct == '1201') and ins_ent_rl_ass_entty_rl_typ == '27' and ins_ent_rl_ass_mn_dpst_tkng_crprtn_indctr == '1' and prty_instttnl_sctr == 'S121')):
                if ((self.INSTRMNT_RL_TYP == '34' or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1112'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif ((instrmnt_instrmnt_typ_prdct in ('511', '512', '522', '1202') and instrmnt_rpymnt_rghts == '1' and ins_ent_rl_ass_entty_rl_typ == '27' and ins_ent_rl_ass_mn_dpst_tkng_crprtn_indctr == '1' and prty_instttnl_sctr == 'S122_A')):
                if ((self.INSTRMNT_RL_TYP == '34' or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1113'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif instrmnt_instrmnt_typ_prdct == '2':
                if (((self.INSTRMNT_RL_TYP == '34' and ins_ent_rl_ass_entty_rl_typ == '8' and ins_ent_rl_ass_prty_id != ins_ent_rl_ass_rprtng_agnt_id) or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1115'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif ((instrmnt_instrmnt_typ_prdct in ('10', '380', '5', '6', '7', '8', '9') and otc_drvtv_hdg_accntng_hdg_indctr == '2')):
                if ((self.INSTRMNT_RL_TYP in ('34', '102') or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1114'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif ((instrmnt_instrmnt_typ_prdct in ('10', '380', '5', '6', '7', '8', '9') and otc_drvtv_hdg_accntng_hdg_indctr == '1')):
                if ((self.INSTRMNT_RL_TYP == '34' or (self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '2'))):
                    return '1119'
                elif ((self.INSTRMNT_RL_TYP == '35' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
