# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT.DFLT_STTS_DRVD.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT(models.Model):
    """Auto-generated derivation for DFLT_STTS_DRVD."""

    @property
    @lineage(dependencies={'theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN.theSCRTY_PSTN.theENTTY_RL.thePRTY.DFLT_STTS'})
    def DFLT_STTS_DRVD(self):
        """
        Auto-generated from rule: R_DER_DFLT_STTS_DRVD_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_EIL.DFLT_STTS_DRVD = CASE WHEN BIRD_PRTY_IL.DFLT_STTS IN ('18', '19', '20') THEN '6' ELSE '14' END
        """
        # Initialize fields from related tables
        lbsrspppa = self.theLNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ASSGNMNT
        lsbsrsp = lbsrspppa.theLNG_SHRT_BLNC_SHT_RCGNSD_SCRTY_PSTN if lbsrspppa is not None else None
        bsrnbsrsp = lsbsrsp.theBLNC_SHT_RCGNSD_NN_BLNC_SHT_RCGNSD_SCRTY_PSTN if lsbsrsp is not None else None
        scrty_pstn = bsrnbsrsp.theSCRTY_PSTN if bsrnbsrsp is not None else None
        entty_rl = scrty_pstn.theENTTY_RL if scrty_pstn is not None else None
        prty = entty_rl.thePRTY if entty_rl is not None else None
        prty_dflt_stts = prty.DFLT_STTS if prty is not None else None
        if prty_dflt_stts in ('18', '19', '20'):
            return '6'
        else:
            return '14'

    class Meta:
        pass
