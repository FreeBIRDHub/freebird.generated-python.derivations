# coding=UTF-8
"""
Auto-generated derivation for LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN(models.Model):
    """Auto-generated derivation for TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'HLD_SL_INDCTR', 'LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP', 'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.SCRTY_EXCHNG_TRDBL_DRVTV_PSTN_TYP', 'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.NGTBL_SCRTY_INDCTR', 'theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_EXCHNG_TRDBL_DRVTV_TYP'})
    def TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_EIL.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V = CASE WHEN (((BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('11', '14', '13') AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.NGTBL_SCRTY_INDCTR = '1') OR BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('6', '5')) AND BIRD_SCRTY_PSTN_IL.SCRTY_EXCHNG_TRDBL_DRVTV_PSTN_TYP = '6') THEN CASE WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '6' OR (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '5' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '2')) THEN '1121' WHEN (BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP = '5' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.HLD_SL_INDCTR = '1') THEN '1125' END ELSE NULL END
        """
        # Initialize fields from related tables
        bsrnbsrsp = self.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN
        scrty_pstn = bsrnbsrsp.theSCRTY_PSTN if bsrnbsrsp is not None else None
        scr_exc_trd_drv = scrty_pstn.theSCRTY_EXCHNG_TRDBL_DRVTV if scrty_pstn is not None else None
        scr_exc_trd_drv_ngtbl_scrty_indctr = scr_exc_trd_drv.NGTBL_SCRTY_INDCTR if scr_exc_trd_drv is not None else None
        scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ = scr_exc_trd_drv.SCRTY_EXCHNG_TRDBL_DRVTV_TYP if scr_exc_trd_drv is not None else None
        scrty_pstn_scrty_exchng_trdbl_drvtv_pstn_typ = scrty_pstn.SCRTY_EXCHNG_TRDBL_DRVTV_PSTN_TYP if scrty_pstn is not None else None
        if ((((scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('11', '14', '13') and scr_exc_trd_drv_ngtbl_scrty_indctr == '1') or scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('6', '5')) and scrty_pstn_scrty_exchng_trdbl_drvtv_pstn_typ == '6')):
                if ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '6' or (self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '5' and self.HLD_SL_INDCTR == '2'))):
                    return '1121'
                elif ((self.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_TYP == '5' and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
