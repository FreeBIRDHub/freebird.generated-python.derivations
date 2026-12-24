# coding=UTF-8
"""
Auto-generated derivation for CRDT_FCLTY.DFLT_STTS_DRVD.

This file was generated from ECB sddlogicaltransformationrule data.
Manual edits may be overwritten when regenerating.
"""

from django.db import models
from pybirdai.annotations.decorators import lineage
from dateutil.relativedelta import relativedelta

class CRDT_FCLTY(models.Model):
    """Auto-generated derivation for DFLT_STTS_DRVD."""

    @property
    @lineage(dependencies={'INSTRMNT_to_theCRDT_FCLTYs.INSTRMNT_RL_to_theINSTRMNTs.DFLT_STTS', 'PRTY_IL.DFLT_STTS'})
    def DFLT_STTS_DRVD(self):
        """
        Auto-generated from rule: R_DER_DFLT_STTS_DRVD_2
        Source: IL -> EIL
        
        Original algorithm:
        SET BIRD_CRDT_FCLTY_EIL.DFLT_STTS_DRVD = CASE WHEN (BIRD_INSTRMNT_RL_IL.DFLT_STTS IN ('18', '19', '20') OR BIRD_PRTY_IL.DFLT_STTS IN ('18', '19', '20')) THEN '6' ELSE '14' END
        """
        # Initialize fields from related tables
        instrmnt_rows = list(self.INSTRMNT_to_theCRDT_FCLTYs.all()[:2])
        instrmnt = instrmnt_rows[0] if len(instrmnt_rows) == 1 else None
        instrmnt_rl_rows = list(instrmnt.INSTRMNT_RL_to_theINSTRMNTs.all()[:2]) if instrmnt is not None else []
        instrmnt_rl = instrmnt_rl_rows[0] if len(instrmnt_rl_rows) == 1 else None
        instrmnt_rl_dflt_stts = instrmnt_rl.DFLT_STTS if instrmnt_rl is not None else None
        holds_1 = False
        for crd_fcl_ent_rl_ass in list(self.CRDT_FCLTY_ENTTY_RL_ASSGNMNT_to_theCRDT_FCLTYs.all()) or [None]:
            entty_rl = crd_fcl_ent_rl_ass.theENTTY_RL if crd_fcl_ent_rl_ass is not None else None
            prty = entty_rl.thePRTY if entty_rl is not None else None
            prty_dflt_stts = prty.DFLT_STTS if prty is not None else None
            if ((instrmnt_rl_dflt_stts in ('18', '19', '20') or prty_dflt_stts in ('18', '19', '20'))):
                holds_1 = True
        if holds_1:
            return '6'
        else:
            return '14'

    class Meta:
        pass
