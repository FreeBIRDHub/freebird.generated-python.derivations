# coding=UTF-8
"""
Auto-generated derivation for SCRTY_EXCHNG_TRDBL_DRVTV.TM_PST_DU_BND.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class SCRTY_EXCHNG_TRDBL_DRVTV(models.Model):
    """Auto-generated derivation for TM_PST_DU_BND."""

    @property
    @lineage(dependencies={'DT_PST_D', 'DT_RFRNC'})
    def TM_PST_DU_BND(self):
        """
        Auto-generated from rule: R_DER_TM_PST_DU_BND_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_EIL.TM_PST_DU_BND = CASE WHEN BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 0 THEN '1002' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D >= 1 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 30) THEN '75' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 30 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 90) THEN '10' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 90 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 180) THEN '13' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 180 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 365) THEN '17' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 365 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 730) THEN '21' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 730 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 1825) THEN '29' WHEN (BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 1825 AND BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D <= 2555) THEN '84' WHEN BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_RFRNC - BIRD_SCRTY_EXCHNG_TRDBL_DRVTV_IL.DT_PST_D > 2555 THEN '85' ELSE NULL END
        """
        if self.DT_RFRNC is None or self.DT_PST_D is None:
            return None
        days_dt_rfrnc_dt_pst_d = (self.DT_RFRNC - self.DT_PST_D).days
        if days_dt_rfrnc_dt_pst_d <= 0:
            return '1002'
        elif ((days_dt_rfrnc_dt_pst_d >= 1 and days_dt_rfrnc_dt_pst_d <= 30)):
            return '75'
        elif ((days_dt_rfrnc_dt_pst_d > 30 and days_dt_rfrnc_dt_pst_d <= 90)):
            return '10'
        elif ((days_dt_rfrnc_dt_pst_d > 90 and days_dt_rfrnc_dt_pst_d <= 180)):
            return '13'
        elif ((days_dt_rfrnc_dt_pst_d > 180 and days_dt_rfrnc_dt_pst_d <= 365)):
            return '17'
        elif ((days_dt_rfrnc_dt_pst_d > 365 and days_dt_rfrnc_dt_pst_d <= 730)):
            return '21'
        elif ((days_dt_rfrnc_dt_pst_d > 730 and days_dt_rfrnc_dt_pst_d <= 1825)):
            return '29'
        elif ((days_dt_rfrnc_dt_pst_d > 1825 and days_dt_rfrnc_dt_pst_d <= 2555)):
            return '84'
        elif days_dt_rfrnc_dt_pst_d > 2555:
            return '85'
        else:
            return None

    class Meta:
        pass
