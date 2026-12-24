# coding=UTF-8
"""
Auto-generated derivation for RPRCHS_TRNSCTN_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT.PRTCTN_VL.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class RPRCHS_TRNSCTN_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT(models.Model):
    """Auto-generated derivation for PRTCTN_VL."""

    @property
    @lineage(dependencies={'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.FV', 'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.NMNL_AMNT', 'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_EXCHNG_TRDBL_DRVTV_TYP'})
    def PRTCTN_VL(self):
        """
        Auto-generated from rule: R_DER_PRTCTN_VL_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_RPRCHS_TRNSCTN_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_ASSGNMNT_EIL.PRTCTN_VL = CASE WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('5', '6') AND BIRD_BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.FV IS NOT NULL) THEN BIRD_BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.FV WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('14', '11', '13') AND BIRD_BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.NMNL_AMNT IS NOT NULL) THEN BIRD_BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.NMNL_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        bsrnbsrsp = self.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN
        bsrnbsrsp_fv = bsrnbsrsp.FV if bsrnbsrsp is not None else None
        bsrnbsrsp_nmnl_amnt = bsrnbsrsp.NMNL_AMNT if bsrnbsrsp is not None else None
        scrty_pstn = bsrnbsrsp.theSCRTY_PSTN if bsrnbsrsp is not None else None
        scr_exc_trd_drv = scrty_pstn.theSCRTY_EXCHNG_TRDBL_DRVTV if scrty_pstn is not None else None
        scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ = scr_exc_trd_drv.SCRTY_EXCHNG_TRDBL_DRVTV_TYP if scr_exc_trd_drv is not None else None
        if ((scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('5', '6') and bsrnbsrsp_fv != None)):
            return bsrnbsrsp_fv
        elif ((scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('14', '11', '13') and bsrnbsrsp_nmnl_amnt != None)):
            return bsrnbsrsp_nmnl_amnt
        else:
            return None

    class Meta:
        pass
