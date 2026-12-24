# coding=UTF-8
"""
Auto-generated derivation for DBT_SCRTY_ISSD.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class DBT_SCRTY_ISSD(models.Model):
    """Auto-generated derivation for TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'ACCNTNG_CLSSFCTN', 'HLD_SL_INDCTR', 'theSCRTY_EXCHNG_TRDBL_DRVTV.NGTBL_SCRTY_INDCTR', 'theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_PSTN_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_to_theSCRTY_PSTNs.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_to_theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTNs.SCRTY_PSTN_RL_TYP'})
    def TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_DBT_SCRTY_ISSD_EIL.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V = CASE WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.NGTBL_SCRTY_INDCTR = '1' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '2') THEN CASE WHEN (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('35', '31', '33') OR (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('21', '23', '25') AND BIRD_DBT_SCRTY_ISSD_IL.HLD_SL_INDCTR = '2')) THEN '1123' WHEN (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('21', '23', '25') AND BIRD_DBT_SCRTY_ISSD_IL.HLD_SL_INDCTR = '1') THEN '1125' END WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.NGTBL_SCRTY_INDCTR = '2' AND BIRD_LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_IL.SCRTY_PSTN_RL_TYP = '2') THEN CASE WHEN (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('35', '31', '33') OR (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('21', '23', '25') AND BIRD_DBT_SCRTY_ISSD_IL.HLD_SL_INDCTR = '2')) THEN '1122' WHEN (BIRD_DBT_SCRTY_ISSD_IL.ACCNTNG_CLSSFCTN IN ('21', '23', '25') AND BIRD_DBT_SCRTY_ISSD_IL.HLD_SL_INDCTR = '1') THEN '1125' END ELSE NULL END
        """
        # Initialize fields from related tables
        scr_exc_trd_drv = self.theSCRTY_EXCHNG_TRDBL_DRVTV
        scrty_pstn_rows = list(scr_exc_trd_drv.SCRTY_PSTN_to_theSCRTY_EXCHNG_TRDBL_DRVTVs.all()[:2]) if scr_exc_trd_drv is not None else []
        scrty_pstn = scrty_pstn_rows[0] if len(scrty_pstn_rows) == 1 else None
        bsrnbsrsp_rows = list(scrty_pstn.BLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN_to_theSCRTY_PSTNs.all()[:2]) if scrty_pstn is not None else []
        bsrnbsrsp = bsrnbsrsp_rows[0] if len(bsrnbsrsp_rows) == 1 else None
        lsbsrsp_rows = list(bsrnbsrsp.LNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN_to_theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTNs.all()[:2]) if bsrnbsrsp is not None else []
        lsbsrsp = lsbsrsp_rows[0] if len(lsbsrsp_rows) == 1 else None
        lsbsrsp_scrty_pstn_rl_typ = lsbsrsp.SCRTY_PSTN_RL_TYP if lsbsrsp is not None else None
        scr_exc_trd_drv_ngtbl_scrty_indctr = scr_exc_trd_drv.NGTBL_SCRTY_INDCTR if scr_exc_trd_drv is not None else None
        if ((scr_exc_trd_drv_ngtbl_scrty_indctr == '1' and lsbsrsp_scrty_pstn_rl_typ == '2')):
                if ((self.ACCNTNG_CLSSFCTN in ('35', '31', '33') or (self.ACCNTNG_CLSSFCTN in ('21', '23', '25') and self.HLD_SL_INDCTR == '2'))):
                    return '1123'
                elif ((self.ACCNTNG_CLSSFCTN in ('21', '23', '25') and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        elif ((scr_exc_trd_drv_ngtbl_scrty_indctr == '2' and lsbsrsp_scrty_pstn_rl_typ == '2')):
                if ((self.ACCNTNG_CLSSFCTN in ('35', '31', '33') or (self.ACCNTNG_CLSSFCTN in ('21', '23', '25') and self.HLD_SL_INDCTR == '2'))):
                    return '1122'
                elif ((self.ACCNTNG_CLSSFCTN in ('21', '23', '25') and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
