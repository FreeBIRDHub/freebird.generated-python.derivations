# coding=UTF-8
"""
Auto-generated derivation for LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN.TM_SNC_INTL_RCGNTN.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN(models.Model):
    """Auto-generated derivation for TM_SNC_INTL_RCGNTN."""

    @property
    @lineage(dependencies={'DT_RFRNC', 'TKN_PSSSSN_DT'})
    def TM_SNC_INTL_RCGNTN(self):
        """
        Auto-generated from rule: R_DER_TM_SNC_INTL_RCGNTN_4
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_EIL.TM_SNC_INTL_RCGNTN = CASE WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.DT_RFRNC - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.TKN_PSSSSN_DT >= 0 AND BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.DT_RFRNC - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.TKN_PSSSSN_DT <= 730) THEN '27' WHEN (BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.DT_RFRNC - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.TKN_PSSSSN_DT > 730 AND BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.DT_RFRNC - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.TKN_PSSSSN_DT <= 1825) THEN '29' WHEN BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.DT_RFRNC - BIRD_LNG_BLNC_SHT_RCGNSD_SCRTY_PSTN_PRDNTL_PRTFL_ACCNTNG_CLSSFCTN_ASSGNMNT_TKN_PSSSN_IL.TKN_PSSSSN_DT > 1825 THEN '37' ELSE NULL END
        """
        if self.DT_RFRNC is None or self.TKN_PSSSSN_DT is None:
            return None
        days_dt_rfrnc_tkn_pssssn_dt = (self.DT_RFRNC - self.TKN_PSSSSN_DT).days
        if ((days_dt_rfrnc_tkn_pssssn_dt >= 0 and days_dt_rfrnc_tkn_pssssn_dt <= 730)):
            return '27'
        elif ((days_dt_rfrnc_tkn_pssssn_dt > 730 and days_dt_rfrnc_tkn_pssssn_dt <= 1825)):
            return '29'
        elif days_dt_rfrnc_tkn_pssssn_dt > 1825:
            return '37'
        else:
            return None

    class Meta:
        pass
