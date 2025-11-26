from simulation_runner import SimulationOrchestrator

if __name__ == "__main__":
    print("Starting Backend + AI Integration Simulation")
    print("This simulates how the C# backend would provide data to Python AI components")
    print()
    
    orchestrator = SimulationOrchestrator()
    orchestrator.simulate_backend_to_ai_integration()
    
    print("\n" + "=" * 60)
    print("SIMULATION COMPLETE")
    print("The mock data successfully simulates backend-to-AI integration!")