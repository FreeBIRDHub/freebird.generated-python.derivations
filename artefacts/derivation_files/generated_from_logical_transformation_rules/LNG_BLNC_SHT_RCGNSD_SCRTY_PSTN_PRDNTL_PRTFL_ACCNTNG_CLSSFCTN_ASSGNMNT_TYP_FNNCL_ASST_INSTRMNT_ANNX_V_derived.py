# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.TYP_FNNCL_ASST_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT(models.Model):
    """Auto-generated derivation for TYP_FNNCL_ASST_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.HLD_SL_INDCTR', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.NGTBL_SCRTY_INDCTR', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_ENTTY_RL_ASSGNMNT_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.ENTTY_RL_TYP', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_ENTTY_RL_ASSGNMNT_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.PRTY_ID', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_ENTTY_RL_ASSGNMNT_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.RPRTNG_AGNT_ID', 'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_EXCHNG_TRDBL_DRVTV_TYP'})
    def TYP_FNNCL_ASST_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_ASST_INSTRMNT_ANNX_V_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_EIL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V = CASE WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('11', '14', '13', '5') AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.NGTBL_SCRTY_INDCTR = '2') THEN CASE WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '4' OR (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '2')) THEN '1117' WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('11', '14', '13', '5') AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.NGTBL_SCRTY_INDCTR = '1') THEN CASE WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '4' OR (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '2')) THEN '1116' WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP = '6' THEN CASE WHEN ((BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '4' AND BIRD_SCRTY_ENTTY_RL_ASSGNMNT_IL.ENTTY_RL_TYP = '8' AND BIRD_SCRTY_ENTTY_RL_ASSGNMNT_IL.PRTY_ID <> BIRD_SCRTY_ENTTY_RL_ASSGNMNT_IL.RPRTNG_AGNT_ID) OR (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '2')) THEN '1115' WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '3' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '1') THEN '1118' END ELSE NULL END
        """
        # Initialize fields from related tables
        lbsrspppa = self.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT
        lsbsrsp = lbsrspppa.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN if lbsrspppa is not None else None
        lsbsrsp_hld_sl_indctr = lsbsrsp.HLD_SL_INDCTR if lsbsrsp is not None else None
        bsrnbsrsp = lsbsrsp.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN if lsbsrsp is not None else None
        scrty_pstn = bsrnbsrsp.theSCRTY_PSTN if bsrnbsrsp is not None else None
        scr_exc_trd_drv = scrty_pstn.theSCRTY_EXCHNG_TRDBL_DRVTV if scrty_pstn is not None else None
        scr_ent_rl_ass_rows = list(scr_exc_trd_drv.SCRTY_ENTTY_RL_ASSGNMNT_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.all()[:2]) if scr_exc_trd_drv is not None else []
        scr_ent_rl_ass = scr_ent_rl_ass_rows[0] if len(scr_ent_rl_ass_rows) == 1 else None
        scr_ent_rl_ass_entty_rl_typ = scr_ent_rl_ass.ENTTY_RL_TYP if scr_ent_rl_ass is not None else None
        scr_ent_rl_ass_prty_id = scr_ent_rl_ass.PRTY_ID if scr_ent_rl_ass is not None else None
        scr_ent_rl_ass_rprtng_agnt_id = scr_ent_rl_ass.RPRTNG_AGNT_ID if scr_ent_rl_ass is not None else None
        scr_exc_trd_drv_ngtbl_scrty_indctr = scr_exc_trd_drv.NGTBL_SCRTY_INDCTR if scr_exc_trd_drv is not None else None
        scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ = scr_exc_trd_drv.SCRTY_EXCHNG_TRDBL_DRVTV_TYP if scr_exc_trd_drv is not None else None
        if ((scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('11', '14', '13', '5') and scr_exc_trd_drv_ngtbl_scrty_indctr == '2')):
                if ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '4' or (self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '2'))):
                    return '1117'
                elif ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '1')):
                    return '1118'
                else:
                    return None
        elif ((scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('11', '14', '13', '5') and scr_exc_trd_drv_ngtbl_scrty_indctr == '1')):
                if ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '4' or (self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '2'))):
                    return '1116'
                elif ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '1')):
                    return '1118'
                else:
                    return None
        elif scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ == '6':
                if (((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '4' and scr_ent_rl_ass_entty_rl_typ == '8' and scr_ent_rl_ass_prty_id != scr_ent_rl_ass_rprtng_agnt_id) or (self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '2'))):
                    return '1115'
                elif ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '3' and lsbsrsp_hld_sl_indctr == '1')):
                    return '1118'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
