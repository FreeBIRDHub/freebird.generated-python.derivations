# coding=UTF-8
"""
Auto-generated derivation for CLLTRL_RL.PRTCTN_VL_TYP.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class CLLTRL_RL(models.Model):
    """Auto-generated derivation for PRTCTN_VL_TYP."""

    @property
    @lineage(dependencies={'CLLTRL_RL_TYP', 'theCLLTRL.CLLTRL_TYP', 'theCLLTRL.LT_SSTNBL_VL', 'theCLLTRL.MRKT_VL', 'theCLLTRL.theSCRTY_EXCHNG_TRDBL_DRVTV.SCRTY_EXCHNG_TRDBL_DRVTV_TYP'})
    def PRTCTN_VL_TYP(self):
        """
        Auto-generated from rule: R_DER_PRTCTN_VL_TYP_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_CLLTRL_RL_EIL.PRTCTN_VL_TYP = CASE WHEN ((BIRD_CLLTRL_IL.CLLTRL_TYP IN ('81', '83', '89', '86', '85', '88', '84', '13') AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1') OR (BIRD_CLLTRL_IL.CLLTRL_TYP = '12' AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('5', '6') AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1')) THEN '1' WHEN (BIRD_CLLTRL_IL.CLLTRL_TYP IN ('8', '106', '107', '108', '10') AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1' AND BIRD_CLLTRL_IL.MRKT_VL IS NULL AND BIRD_CLLTRL_IL.LT_SSTNBL_VL IS NOT NULL) THEN '2' WHEN (BIRD_CLLTRL_IL.CLLTRL_TYP IN ('8', '106', '107', '108', '10') AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1' AND BIRD_CLLTRL_IL.MRKT_VL IS NOT NULL) THEN '3' WHEN ((BIRD_CLLTRL_IL.CLLTRL_TYP IN ('2', '66', '72', '77', '17') AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1') OR (BIRD_CLLTRL_IL.CLLTRL_TYP = '12' AND BIRD_CLLTRL_RL_IL.CLLTRL_RL_TYP = '1' AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.SCRTY_EXCHNG_TRDBL_DRVTV_TYP IN ('3', '4', '11', '13', '14'))) THEN '4' ELSE '5' END
        """
        # Initialize fields from related tables
        clltrl = self.theCLLTRL
        clltrl_clltrl_typ = clltrl.CLLTRL_TYP if clltrl is not None else None
        clltrl_lt_sstnbl_vl = clltrl.LT_SSTNBL_VL if clltrl is not None else None
        clltrl_mrkt_vl = clltrl.MRKT_VL if clltrl is not None else None
        scr_exc_trd_drv = clltrl.theSCRTY_EXCHNG_TRDBL_DRVTV if clltrl is not None else None
        scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ = scr_exc_trd_drv.SCRTY_EXCHNG_TRDBL_DRVTV_TYP if scr_exc_trd_drv is not None else None
        if (((clltrl_clltrl_typ in ('81', '83', '89', '86', '85', '88', '84', '13') and self.CLLTRL_RL_TYP == '1') or (clltrl_clltrl_typ == '12' and scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('5', '6') and self.CLLTRL_RL_TYP == '1'))):
            return '1'
        elif ((clltrl_clltrl_typ in ('8', '106', '107', '108', '10') and self.CLLTRL_RL_TYP == '1' and clltrl_mrkt_vl == None and clltrl_lt_sstnbl_vl != None)):
            return '2'
        elif ((clltrl_clltrl_typ in ('8', '106', '107', '108', '10') and self.CLLTRL_RL_TYP == '1' and clltrl_mrkt_vl != None)):
            return '3'
        elif (((clltrl_clltrl_typ in ('2', '66', '72', '77', '17') and self.CLLTRL_RL_TYP == '1') or (clltrl_clltrl_typ == '12' and self.CLLTRL_RL_TYP == '1' and scr_exc_trd_drv_scrty_exchng_trdbl_drvtv_typ in ('3', '4', '11', '13', '14')))):
            return '4'
        else:
            return '5'

    class Meta:
        pass
