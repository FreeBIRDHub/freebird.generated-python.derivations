# coding=UTF-8
"""
Auto-generated derivation for EXCHNG_TRDBL_DRVTV_PSTN_RL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class EXCHNG_TRDBL_DRVTV_PSTN_RL(models.Model):
    """Auto-generated derivation for TYP_FNNCL_ASST_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'ACCNTNG_STNDRD', 'EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP', 'HLD_SL_INDCTR', 'theEXCHNG_TRDBL_DRVTV_PSTN.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_EXCHNG_TRDBL_DRVTV_TYP'})
    def TYP_FNNCL_ASST_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_ASST_INSTRMNT_ANNX_V_4
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_EIL.TYP_FNNCL_ASST_INSTRMNT_ANNX_V = CASE WHEN BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('3', '4') THEN CASE WHEN ((BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP <> '42' AND (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '15' OR (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '12' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.ACCNTNG_STNDRD = '1'))) OR (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP <> '41' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '17' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.HLD_SL_INDCTR = '2')) THEN '1114' WHEN (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP <> '41' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '17' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END WHEN BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('3', '4') THEN CASE WHEN ((BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '42' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '15') OR (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '41' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '17' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.HLD_SL_INDCTR = '2')) THEN '1119' WHEN (BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '41' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP = '17' AND BIRD_EXCHNG_TRDBL_DRVTV_PSTN_RL_IL.HLD_SL_INDCTR = '1') THEN '1118' END ELSE NULL END
        """
        # Initialize fields from related tables
        exc_trd_drv_pst = self.theEXCHNG_TRDBL_DRVTV_PSTN
        scr_exc_trd_drv = exc_trd_drv_pst.theSCRTY_EXCHNG_TRDBL_DRVTV if exc_trd_drv_pst is not None else None
        scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ = scr_exc_trd_drv.SCRTY_EXCHNG_TRDBL_DRVTV_TYP if scr_exc_trd_drv is not None else None
        if scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('3', '4'):
                if (((self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP != '42' and (self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '15' or (self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '12' and self.ACCNTNG_STNDRD == '1'))) or (self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP != '41' and self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '17' and self.HLD_SL_INDCTR == '2'))):
                    return '1114'
                elif ((self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP != '41' and self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '17' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        elif scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('3', '4'):
                if (((self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '42' and self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '15') or (self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '41' and self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '17' and self.HLD_SL_INDCTR == '2'))):
                    return '1119'
                elif ((self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '41' and self.EXCHNG_TRDBL_DRVTV_PSTN_RL_TYP == '17' and self.HLD_SL_INDCTR == '1')):
                    return '1118'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
