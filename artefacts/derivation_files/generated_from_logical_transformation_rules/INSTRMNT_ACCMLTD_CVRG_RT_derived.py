# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT.ACCMLTD_CVRG_RT.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT(models.Model):
    """Auto-generated derivation for ACCMLTD_CVRG_RT."""

    @property
    @lineage(dependencies={'GRSS_CRRYNG_AMNT', 'INSTRMNT_RL_to_theINSTRMNTs.ACCMLTD_CHNGS_FV_CR', 'INSTRMNT_RL_to_theINSTRMNTs.ACCMLTD_IMPRMNT', 'INSTRMNT_RL_to_theINSTRMNTs.ACCNTNG_CLSSFCTN', 'INSTRMNT_RL_to_theINSTRMNTs.GNRL_ALLWNCS_BNK_RSK', 'INSTRMNT_RL_to_theINSTRMNTs.GNRL_ALLWNCS_CRDT_RSK', 'INSTRMNT_RL_to_theINSTRMNTs.IMPRMNT_STTS', 'INSTRMNT_RL_to_theINSTRMNTs.SBJCT_IMPRMNT_INDCTR', 'PRTY_IL.PRFRMNG_STTS'})
    def ACCMLTD_CVRG_RT(self):
        """
        Auto-generated from rule: R_DER_ACCMLTD_CVRG_RT_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_EIL.ACCMLTD_CVRG_RT = CASE WHEN (BIRD_INSTRMNT_RL_IL.SBJCT_IMPRMNT_INDCTR = '1' AND (BIRD_INSTRMNT_RL_IL.ACCNTNG_CLSSFCTN IN ('14', '45', '6', '8', '73', '74') OR (BIRD_INSTRMNT_RL_IL.ACCNTNG_CLSSFCTN IN ('77', '76', '9') AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '26')) AND BIRD_INSTRMNT_RL_IL.ACCMLTD_IMPRMNT IS NOT NULL AND BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT IS NOT NULL) THEN BIRD_INSTRMNT_RL_IL.ACCMLTD_IMPRMNT / BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT WHEN (BIRD_INSTRMNT_RL_IL.SBJCT_IMPRMNT_INDCTR = '2' AND BIRD_PRTY_IL.PRFRMNG_STTS = '1' AND (BIRD_INSTRMNT_RL_IL.ACCNTNG_CLSSFCTN IN ('40', '43', '41', '44', '49', '7', '9') OR BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '0') AND BIRD_INSTRMNT_RL_IL.ACCMLTD_CHNGS_FV_CR IS NOT NULL AND BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT IS NOT NULL) THEN BIRD_INSTRMNT_RL_IL.ACCMLTD_CHNGS_FV_CR / BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT WHEN (BIRD_INSTRMNT_RL_IL.SBJCT_IMPRMNT_INDCTR = '1' AND BIRD_INSTRMNT_RL_IL.ACCNTNG_CLSSFCTN IN ('77', '76', '9') AND BIRD_INSTRMNT_RL_IL.IMPRMNT_STTS = '21' AND BIRD_INSTRMNT_RL_IL.GNRL_ALLWNCS_BNK_RSK IS NOT NULL AND BIRD_INSTRMNT_RL_IL.GNRL_ALLWNCS_CRDT_RSK IS NOT NULL AND BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT IS NOT NULL) THEN BIRD_INSTRMNT_RL_IL.GNRL_ALLWNCS_BNK_RSK + BIRD_INSTRMNT_RL_IL.GNRL_ALLWNCS_CRDT_RSK / BIRD_INSTRMNT_EIL.GRSS_CRRYNG_AMNT ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt_rl_rows = list(self.INSTRMNT_RL_to_theINSTRMNTs.all()[:2])
        instrmnt_rl = instrmnt_rl_rows[0] if len(instrmnt_rl_rows) == 1 else None
        instrmnt_rl_accmltd_chngs_fv_cr = instrmnt_rl.ACCMLTD_CHNGS_FV_CR if instrmnt_rl is not None else None
        instrmnt_rl_accmltd_imprmnt = instrmnt_rl.ACCMLTD_IMPRMNT if instrmnt_rl is not None else None
        instrmnt_rl_accntng_clssfctn = instrmnt_rl.ACCNTNG_CLSSFCTN if instrmnt_rl is not None else None
        instrmnt_rl_gnrl_allwncs_bnk_rsk = instrmnt_rl.GNRL_ALLWNCS_BNK_RSK if instrmnt_rl is not None else None
        instrmnt_rl_gnrl_allwncs_crdt_rsk = instrmnt_rl.GNRL_ALLWNCS_CRDT_RSK if instrmnt_rl is not None else None
        instrmnt_rl_imprmnt_stts = instrmnt_rl.IMPRMNT_STTS if instrmnt_rl is not None else None
        instrmnt_rl_sbjct_imprmnt_indctr = instrmnt_rl.SBJCT_IMPRMNT_INDCTR if instrmnt_rl is not None else None
        prty_prfrmng_stts = self.thePRTY.PRFRMNG_STTS if self.thePRTY else None
        if ((instrmnt_rl_sbjct_imprmnt_indctr == '1' and (instrmnt_rl_accntng_clssfctn in ('14', '45', '6', '8', '73', '74') or (instrmnt_rl_accntng_clssfctn in ('77', '76', '9') and instrmnt_rl_imprmnt_stts == '26')) and instrmnt_rl_accmltd_imprmnt != None and self.GRSS_CRRYNG_AMNT != None)):
            return (instrmnt_rl_accmltd_imprmnt / self.GRSS_CRRYNG_AMNT) if self.GRSS_CRRYNG_AMNT else None
        elif ((instrmnt_rl_sbjct_imprmnt_indctr == '2' and prty_prfrmng_stts == '1' and (instrmnt_rl_accntng_clssfctn in ('40', '43', '41', '44', '49', '7', '9') or instrmnt_rl_imprmnt_stts == '0') and instrmnt_rl_accmltd_chngs_fv_cr != None and self.GRSS_CRRYNG_AMNT != None)):
            return (instrmnt_rl_accmltd_chngs_fv_cr / self.GRSS_CRRYNG_AMNT) if self.GRSS_CRRYNG_AMNT else None
        elif ((instrmnt_rl_sbjct_imprmnt_indctr == '1' and instrmnt_rl_accntng_clssfctn in ('77', '76', '9') and instrmnt_rl_imprmnt_stts == '21' and instrmnt_rl_gnrl_allwncs_bnk_rsk != None and instrmnt_rl_gnrl_allwncs_crdt_rsk != None and self.GRSS_CRRYNG_AMNT != None)):
            return (instrmnt_rl_gnrl_allwncs_bnk_rsk + instrmnt_rl_gnrl_allwncs_crdt_rsk / self.GRSS_CRRYNG_AMNT) if self.GRSS_CRRYNG_AMNT else None
        else:
            return None

    class Meta:
        pass
