from abc import ABC, abstractmethod

from ultron.domain.plan import Plan
from ultron.domain.goal import Goal


class Planner(ABC):

    @abstractmethod
    def create_plan(
        self,
        goal: Goal,
    ) -> Plan:
        raise NotImplementedError