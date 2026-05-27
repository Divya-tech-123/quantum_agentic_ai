import sys
import argparse
import time
from backend.agents.orchestrator import HybridOrchestrator

def run_demo():
    print("⚛️ Quantum AI Agent - Quick Demo Mode")
    print("====================================")
    
    orchestrator = HybridOrchestrator()
    queries = [
        "What is quantum entanglement?",
        "Optimize my investment portfolio with returns [10%, 15%, 8%] and risks [12%, 24%, 10%]",
        "Analyze cybersecurity vulnerability of RSA-1024"
    ]
    
    for q in queries:
        print(f"\n💬 User Query: '{q}'")
        print("-" * 50)
        
        res = orchestrator.chat_response(q)
        
        print("\n🧠 Multi-Agent Orchestration Logs:")
        for step in res["steps"]:
            print(f"  [{step['agent']}] {step['message']}")
            
        print("\n🤖 Final Chatbot Response:")
        print(res["response"])
        print(f"\n⏱️ Computation Time: {res['execution_time_ms']} ms")
        print("=" * 60)
        time.sleep(1)

def run_interactive():
    print("⚛️ Quantum AI Agent - Interactive Console")
    print("=========================================")
    print("Initialize hybrid agent orchestrator...")
    orchestrator = HybridOrchestrator()
    print("Agent ready. Type 'exit' or 'quit' to close.")
    print("-----------------------------------------")
    
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.strip().lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
                
            if not user_input.strip():
                continue
                
            res = orchestrator.chat_response(user_input)
            
            print("\n[AI Orchestrator Thinking Trace]")
            for step in res["steps"]:
                print(f"  -> [{step['agent']}]: {step['message']}")
                
            print(f"\nAssistant: {res['response']}")
            print(f"\n[Time: {res['execution_time_ms']} ms]")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quantum AI Agent CLI Console")
    parser.add_argument("--demo", action="store_true", help="Run a quick predefined demonstration of the quantum capabilities.")
    args = parser.parse_args()
    
    # Add backend path to sys path to resolve module imports when run from root
    import os
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    if args.demo:
        run_demo()
    else:
        run_interactive()
