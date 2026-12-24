# coding=UTF-8
"""
Auto-generated derivation for CRDT_FCLTY.TM_PST_DU_BND.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class CRDT_FCLTY(models.Model):
    """Auto-generated derivation for TM_PST_DU_BND."""

    @property
    @lineage(dependencies={'DT_RFRNC', 'INSTRMNT_to_theCRDT_FCLTYs.INSTRMNT_RL_to_theINSTRMNTs.DT_PST_D'})
    def TM_PST_DU_BND(self):
        """
        Auto-generated from rule: R_DER_TM_PST_DU_BND_3
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_CRDT_FCLTY_EIL.TM_PST_DU_BND = CASE WHEN BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 0 THEN '1002' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D >= 1 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 30) THEN '75' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 30 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 90) THEN '10' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 90 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 180) THEN '13' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 180 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 365) THEN '17' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 365 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 730) THEN '21' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 730 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 1825) THEN '29' WHEN (BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 1825 AND BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D <= 2555) THEN '84' WHEN BIRD_CRDT_FCLTY_IL.DT_RFRNC - BIRD_INSTRMNT_RL_IL.DT_PST_D > 2555 THEN '85' ELSE NULL END
        """
        # Initialize fields from related tables
        instrmnt_rows = list(self.INSTRMNT_to_theCRDT_FCLTYs.all()[:2])
        instrmnt = instrmnt_rows[0] if len(instrmnt_rows) == 1 else None
        instrmnt_rl_rows = list(instrmnt.INSTRMNT_RL_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        instrmnt_rl = instrmnt_rl_rows[0] if len(instrmnt_rl_rows) == 1 else None
        instrmnt_rl_dt_pst_d = instrmnt_rl.DT_PST_D if instrmnt_rl is not None else None
        if self.DT_RFRNC is None or instrmnt_rl_dt_pst_d is None:
            return None
        days_dt_rfrnc_instrmnt_rl_dt_pst_d = (self.DT_RFRNC - instrmnt_rl_dt_pst_d).days
        if days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 0:
            return '1002'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d >= 1 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 30)):
            return '75'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 30 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 90)):
            return '10'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 90 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 180)):
            return '13'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 180 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 365)):
            return '17'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 365 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 730)):
            return '21'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 730 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 1825)):
            return '29'
        elif ((days_dt_rfrnc_instrmnt_rl_dt_pst_d > 1825 and days_dt_rfrnc_instrmnt_rl_dt_pst_d <= 2555)):
            return '84'
        elif days_dt_rfrnc_instrmnt_rl_dt_pst_d > 2555:
            return '85'
        else:
            return None

    class Meta:
        pass
