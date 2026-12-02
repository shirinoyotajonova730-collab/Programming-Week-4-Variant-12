def calculate_tickets_value(ticket_type, tickets_resolved, priority_level):
    price = 0

    if ticket_type == "technical":
        if priority_level == "low":
            price = 20
        elif priority_level == "medium":
            price = 35
        elif priority_level == "high":
            price = 55
    elif ticket_type == "billing":
        if priority_level == "low":
            price = 15
        elif priority_level == "medium":
            price = 25
        elif priority_level == "high":
            price = 40
    elif ticket_type == "general":
        if priority_level == "low":
            price = 10
        elif priority_level == "medium":
            price = 18
        elif priority_level == "high":
            price = 28

    total = price * tickets_resolved
    return total


def calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets):
    expected_tickets = 1000 + (agent_quarters * 100)
    ticket_capacity = expected_tickets - baseline_tickets
    efficiency = (resolved_tickets - baseline_tickets) / ticket_capacity * 100
    return efficiency


def determine_performance_level(efficiency_percent):
    if efficiency_percent < 50:
        return "Developing Level"
    elif efficiency_percent < 60:
        return "Competent Level"
    elif efficiency_percent < 70:
        return "Proficient Level"
    elif efficiency_percent < 85:
        return "Advanced Level"
    else:
        return "Expert Level"


def calculate_performance_bonus(value, tickets, level_multiplier):
    base_bonus = value * 0.05 + tickets * 2
    final_bonus = base_bonus * level_multiplier
    return round(final_bonus, 1)


def get_multiplier(level_name):
    if level_name == "Developing Level":
        return 0.5
    elif level_name == "Competent Level":
        return 1.0
    elif level_name == "Proficient Level":
        return 1.2
    elif level_name == "Advanced Level":
        return 1.5
    elif level_name == "Expert Level":
        return 1.8
    return 1.0


def needs_additional_training(service_weeks, total_tickets, avg_efficiency):
    if service_weeks >= 6 and avg_efficiency < 50:
        return True
    if total_tickets < 100 and avg_efficiency < 60:
        return True
    if service_weeks >= 4 and avg_efficiency < 40:
        return True
    return False


def quality_report(agent_name, ticket_type, tickets, priority_level, agent_quarters, baseline_tickets, resolved_tickets, service_weeks):
    tickets_value = calculate_tickets_value(ticket_type, tickets, priority_level)
    efficiency = calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets)
    level = determine_performance_level(efficiency)
    multiplier = get_multiplier(level)
    bonus = calculate_performance_bonus(tickets_value, tickets, multiplier)
    training = needs_additional_training(service_weeks, tickets, efficiency)

    if training:
        training_text = "Yes"
        recommendation = "Additional training is recommended."
    else:
        training_text = "No"
        recommendation = "Keep up the good work."

    print()
    print("=" * 50)
    print(f"Quality Report for: {agent_name}")
    print("-" * 50)
    print(f"Ticket Type: {ticket_type}")
    print(f"Tickets Resolved: {tickets}")
    print(f"Priority Level: {priority_level}")
    print(f"Tickets Value: ${tickets_value}")
    print("Efficiency Analysis:")
    print(f"  Experience: {agent_quarters} quarters, Baseline: {baseline_tickets}, Resolved Tickets: {resolved_tickets}")
    print(f"  Efficiency: {efficiency:.1f}%")
    print(f"  Performance Level: {level}")
    print(f"Performance Bonus: ${bonus}")
    print(f"Service Weeks: {service_weeks}")
    print(f"Additional Training Needed: {training_text}")
    print(f"Recommendation: {recommendation}")


print("CUSTOMER SERVICE QUALITY MONITOR")
quality_report("Harper", "technical", 45, "high", 3, 800, 1150, 3)
quality_report("Indigo", "billing", 60, "medium", 5, 900, 1300, 5)
quality_report("Jesse", "general", 30, "low", 8, 850, 950, 7)
