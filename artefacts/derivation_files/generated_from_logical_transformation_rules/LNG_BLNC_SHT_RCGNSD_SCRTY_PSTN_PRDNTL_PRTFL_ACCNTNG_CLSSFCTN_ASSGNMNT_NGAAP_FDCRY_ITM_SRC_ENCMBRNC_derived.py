# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_NGAAP_FDCRY_ITM.SRC_ENCMBRNC.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_NGAAP_FDCRY_ITM(models.Model):
    """Auto-generated derivation for SRC_ENCMBRNC."""

    @property
    @lineage(dependencies={'EXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT_IL.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP', 'INSTRMNT_IL.INSTRMNT_TYP_PRDCT', 'SCRTY_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.ENCMBRD_ASST_INDCTR', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.ASST_PL_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT_to_theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTNs.SCRTY_PSTN_BLNC_SHT_RCGNSD_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.RPRCHS_TRNSCTN_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_GVN_ASSGNMNT_to_theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTNs.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.SCRTY_PSTN_RL_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theENTTY_RL.thePRTY.PRTY_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.CLLTRL_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.CLLTRL_RL_to_theCLLTRLs.INSTRMNT_CLLTRL_ASSGNMNT_to_theCLLTRL_RLs.CLLTRL_RL_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.DBT_SCRTY_ISSD_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.DBT_SCRTY_ISSD_PRTCN_ARRNGMNT_GVN_ASSGNMNT_to_theDBT_SCRTY_ISSDs.PRTCTN_ARRNGMNT_RL_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.DBT_SCRTY_ISSD_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.TYP_PRDCT'})
    def SRC_ENCMBRNC(self):
        """
        Auto-generated from rule: R_DER_SRC_ENCMBRNC_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_NGAAP_FDCRY_ITM_EIL.SRC_ENCMBRNC = CASE WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2' AND BIRD_SCRTY_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '36' AND BIRD_PRTY_IL.PRTY_TYP IN ('37', '38')) THEN '5' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_ASST_PL_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT_IL.SCRTY_PSTN_BLNC_SHT_RCGNSD_TYP = '1' AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT = '630') THEN '10' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_ASST_PL_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT_IL.SCRTY_PSTN_BLNC_SHT_RCGNSD_TYP = '1' AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT = '620') THEN '11' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2' AND BIRD_DBT_SCRTY_ISSD_PRTCN_ARRNGMNT_GVN_ASSGNMNT_IL.PRTCTN_ARRNGMNT_RL_TYP = '2' AND BIRD_DBT_SCRTY_ISSD_IL.TYP_PRDCT IN ('651', '652', '610', '640', '650')) THEN '12' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT_IL.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP = '2') THEN '6' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2' AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('5', '6', '7', '8', '9', '10', '380')) THEN '7' WHEN (BIRD_SCRTY_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '14' AND BIRD_PRTY_IL.PRTY_TYP IN ('6', '7', '5', '9', '19', '25', '34', '32', '36', '33', '35', '26', '18', 'S11', 'S121', 'S122_A') AND BIRD_RPRCHS_TRNSCTN_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_GVN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP IN ('3', '4')) THEN '8' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2' AND BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('522', '1202', '1201')) THEN '9' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '1' AND BIRD_INSTRMNT_CLLTRL_ASSGNMNT_IL.CLLTRL_RL_TYP = '2') THEN '13' WHEN BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.ENCMBRD_ASST_INDCTR = '1' THEN '1' END
        """
        # Initialize fields from related tables
        lbsrspppaca = self.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT
        lbsrspppa = lbsrspppaca.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT if lbsrspppaca is not None else None
        lsbsrsp = lbsrspppa.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN if lbsrspppa is not None else None
        aplbsrspa_rows = list(lsbsrsp.ASST_PL_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT_to_theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTNs.all()[:2]) if lsbsrsp is not None else []
        aplbsrspa = aplbsrspa_rows[0] if len(aplbsrspa_rows) == 1 else None
        aplbsrspa_scrty_pstn_blnc_sht_rcgnsd_typ = aplbsrspa.SCRTY_PSTN_BLNC_SHT_RCGNSD_TYP if aplbsrspa is not None else None
        bsrnbsrsp = lsbsrsp.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN if lsbsrsp is not None else None
        scrty_pstn = bsrnbsrsp.theSCRTY_PSTN if bsrnbsrsp is not None else None
        scr_exc_trd_drv = scrty_pstn.theSCRTY_EXCHNG_TRDBL_DRVTV if scrty_pstn is not None else None
        dbt_scrty_issd_rows = list(scr_exc_trd_drv.DBT_SCRTY_ISSD_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.all()[:2]) if scr_exc_trd_drv is not None else []
        dbt_scrty_issd = dbt_scrty_issd_rows[0] if len(dbt_scrty_issd_rows) == 1 else None
        dbt_scrty_issd_typ_prdct = dbt_scrty_issd.TYP_PRDCT if dbt_scrty_issd is not None else None
        dsipaga_rows = list(dbt_scrty_issd.DBT_SCRTY_ISSD_PRTCN_ARRNGMNT_GVN_ASSGNMNT_to_theDBT_SCRTY_ISSDs.all()[:2]) if dbt_scrty_issd is not None else []
        dsipaga = dsipaga_rows[0] if len(dsipaga_rows) == 1 else None
        dsipaga_prtctn_arrngmnt_rl_typ = dsipaga.PRTCTN_ARRNGMNT_RL_TYP if dsipaga is not None else None
        etdppaa_exchng_trdbl_drvtv_prtcn_arrngmnt_assgnmnt_typ = self.theEXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT.EXCHNG_TRDBL_DRVTV_PRTCN_ARRNGMNT_ASSGNMNT_TYP if self.theEXCHNG_TRDBL_DRVTV_PSTN_PRTCN_ARRNGMNT_ASSGNMNT else None
        clltrl_rows = list(scr_exc_trd_drv.CLLTRL_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.all()[:2]) if scr_exc_trd_drv is not None else []
        clltrl = clltrl_rows[0] if len(clltrl_rows) == 1 else None
        clltrl_rl_rows = list(clltrl.CLLTRL_RL_to_theCLLTRLs.all()[:2]) if clltrl is not None else []
        clltrl_rl = clltrl_rl_rows[0] if len(clltrl_rl_rows) == 1 else None
        ins_cll_ass_rows = list(clltrl_rl.INSTRMNT_CLLTRL_ASSGNMNT_to_theCLLTRL_RLs.all()[:2]) if clltrl_rl is not None else []
        ins_cll_ass = ins_cll_ass_rows[0] if len(ins_cll_ass_rows) == 1 else None
        ins_cll_ass_clltrl_rl_typ = ins_cll_ass.CLLTRL_RL_TYP if ins_cll_ass is not None else None
        instrmnt_instrmnt_typ_prdct = self.theINSTRMNT.INSTRMNT_TYP_PRDCT if self.theINSTRMNT else None
        lbsrspppaca_encmbrd_asst_indctr = lbsrspppaca.ENCMBRD_ASST_INDCTR if lbsrspppaca is not None else None
        lsbsrsp_scrty_pstn_rl_typ = lsbsrsp.SCRTY_PSTN_RL_TYP if lsbsrsp is not None else None
        entty_rl = scrty_pstn.theENTTY_RL if scrty_pstn is not None else None
        prty = entty_rl.thePRTY if entty_rl is not None else None
        prty_prty_typ = prty.PRTY_TYP if prty is not None else None
        rtlbsrspga_rows = list(lsbsrsp.RPRCHS_TRNSCTN_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_GVN_ASSGNMNT_to_theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTNs.all()[:2]) if lsbsrsp is not None else []
        rtlbsrspga = rtlbsrspga_rows[0] if len(rtlbsrspga_rows) == 1 else None
        rtlbsrspga_lng_shrt_blnc_sht_rcgnsd_scrty_pstn_typ = rtlbsrspga.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP if rtlbsrspga is not None else None
        scr_ent_rl_ass_entty_rl_typ = self.theSCRTY_ENTTY_RL_ASSGNMNT.ENTTY_RL_TYP if self.theSCRTY_ENTTY_RL_ASSGNMNT else None
        if ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2' and scr_ent_rl_ass_entty_rl_typ == '36' and prty_prty_typ in ('37', '38'))):
            return '5'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and aplbsrspa_scrty_pstn_blnc_sht_rcgnsd_typ == '1' and dbt_scrty_issd_typ_prdct == '630')):
            return '10'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and aplbsrspa_scrty_pstn_blnc_sht_rcgnsd_typ == '1' and dbt_scrty_issd_typ_prdct == '620')):
            return '11'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2' and dsipaga_prtctn_arrngmnt_rl_typ == '2' and dbt_scrty_issd_typ_prdct in ('651', '652', '610', '640', '650'))):
            return '12'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2' and etdppaa_exchng_trdbl_drvtv_prtcn_arrngmnt_assgnmnt_typ == '2')):
            return '6'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2' and instrmnt_instrmnt_typ_prdct in ('5', '6', '7', '8', '9', '10', '380'))):
            return '7'
        elif ((scr_ent_rl_ass_entty_rl_typ == '14' and prty_prty_typ in ('6', '7', '5', '9', '19', '25', '34', '32', '36', '33', '35', '26', '18', 'S11', 'S121', 'S122_A') and rtlbsrspga_lng_shrt_blnc_sht_rcgnsd_scrty_pstn_typ in ('3', '4'))):
            return '8'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2' and instrmnt_instrmnt_typ_prdct in ('522', '1202', '1201'))):
            return '9'
        elif ((lsbsrsp_scrty_pstn_rl_typ == '1' and ins_cll_ass_clltrl_rl_typ == '2')):
            return '13'
        elif lbsrspppaca_encmbrd_asst_indctr == '1':
            return '1'
        else:
            return None

    class Meta:
        pass
