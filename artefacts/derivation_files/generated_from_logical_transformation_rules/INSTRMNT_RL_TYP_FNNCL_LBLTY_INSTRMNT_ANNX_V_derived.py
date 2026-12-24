# coding=UTF-8
"""
Auto-generated derivation for INSTRMNT_RL.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class INSTRMNT_RL(models.Model):
    """Auto-generated derivation for TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V."""

    @property
    @lineage(dependencies={'HLD_SL_INDCTR', 'INSTRMNT_RL_TYP', 'theINSTRMNT.INSTRMNT_TYP_PRDCT', 'theINSTRMNT.OTC_DRVTV_HDG_to_theINSTRMNTs.ACCNTNG_HDG_INDCTR'})
    def TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V(self):
        """
        Auto-generated from rule: R_DER_TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V_1
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_INSTRMNT_RL_EIL.TYP_FNNCL_LBLTY_INSTRMNT_ANNX_V = CASE WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('10', '380', '5', '6', '7', '8', '9') AND BIRD_OTC_DRVTV_HDG_IL.ACCNTNG_HDG_INDCTR = '2') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('52', '53') OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1114' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1125' END WHEN (BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('10', '380', '5', '6', '7', '8', '9') AND BIRD_OTC_DRVTV_HDG_IL.ACCNTNG_HDG_INDCTR = '1') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP IN ('52', '53') OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1119' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1125' END WHEN BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('511', '512', '522', '1202', '1022', '162', '163') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '52' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1122' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1125' END WHEN BIRD_INSTRMNT_IL.INSTRMNT_TYP_PRDCT IN ('140', '80', '120', '130') THEN CASE WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '52' OR (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '2')) THEN '1124' WHEN (BIRD_INSTRMNT_RL_IL.INSTRMNT_RL_TYP = '54' AND BIRD_INSTRMNT_RL_IL.HLD_SL_INDCTR = '1') THEN '1125' END ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt = self.theINSTRMNT
        instrmnt_instrmnt_typ_prdct = instrmnt.INSTRMNT_TYP_PRDCT if instrmnt is not None else None
        otc_drvtv_hdg_rows = list(instrmnt.OTC_DRVTV_HDG_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        otc_drvtv_hdg = otc_drvtv_hdg_rows[0] if len(otc_drvtv_hdg_rows) == 1 else None
        otc_drvtv_hdg_accntng_hdg_indctr = otc_drvtv_hdg.ACCNTNG_HDG_INDCTR if otc_drvtv_hdg is not None else None
        if ((instrmnt_instrmnt_typ_prdct in ('10', '380', '5', '6', '7', '8', '9') and otc_drvtv_hdg_accntng_hdg_indctr == '2')):
                if ((self.INSTRMNT_RL_TYP in ('52', '53') or (self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '2'))):
                    return '1114'
                elif ((self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        elif ((instrmnt_instrmnt_typ_prdct in ('10', '380', '5', '6', '7', '8', '9') and otc_drvtv_hdg_accntng_hdg_indctr == '1')):
                if ((self.INSTRMNT_RL_TYP in ('52', '53') or (self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '2'))):
                    return '1119'
                elif ((self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        elif instrmnt_instrmnt_typ_prdct in ('511', '512', '522', '1202', '1022', '162', '163'):
                if ((self.INSTRMNT_RL_TYP == '52' or (self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '2'))):
                    return '1122'
                elif ((self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        elif instrmnt_instrmnt_typ_prdct in ('140', '80', '120', '130'):
                if ((self.INSTRMNT_RL_TYP == '52' or (self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '2'))):
                    return '1124'
                elif ((self.INSTRMNT_RL_TYP == '54' and self.HLD_SL_INDCTR == '1')):
                    return '1125'
                else:
                    return None
        else:
            return None

    class Meta:
        pass
