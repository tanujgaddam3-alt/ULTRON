class AutonomyLoop:
    """
    Continuous autonomy controller.
    """

    def __init__(
        self,
        monitor,
        goal_store,
        priority_engine,
        planner,
        policy,
    ):

        self.monitor = monitor
        self.goal_store = goal_store
        self.priority = priority_engine
        self.planner = planner
        self.policy = policy


    def run_cycle(
        self,
        context: dict,
    ):

        observations = (
            self.monitor.observe(
                context
            )
        )


        goals = self.goal_store.active()


        if not goals:
            return {
                "status": "idle",
                "observations": observations,
            }


        ranked = (
            self.priority.rank(
                goals
            )
        )


        selected_goal = ranked[0]


        permission = (
            self.policy.check(
                "create_task"
            )
        )


        if permission.value != "allow":
            return {
                "status": "waiting_permission",
                "goal": selected_goal,
            }


        plan = (
            self.planner.plan(
                selected_goal
            )
        )


        return {
            "status": "planned",
            "plan": plan,
        }
