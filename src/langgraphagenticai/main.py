import streamlit as st

from src.langgraphagenticai.ui.streamlitui.loadui import LoadstreamlitUI
from src.langgraphagenticai.LLMs.groqllm import GroqLLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlitui.displayui import DisplayResultStreamlit

def load_langgraph_agenticai_app():
    """
    loads and runs the langgraph agentic ai application with streamlit ui.
    This function initializes the ui , handles user input , configure the llm models 

    """

    ui=LoadstreamlitUI()
    user_input=ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from UI")
        return

    if st.session_state.IsFetchButtonClicked:
        user_message = st.session_state.timeframe 
    else :
        user_message = st.chat_input("Enter your message:")

    if user_message:
        try:
        #config llm
            obj_llm_config=GroqLLM(user_controls_input=user_input)
            model=obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: LLM model is not intialized.")
                return
            # Initialize and set up the graph based on use case
            usecase=user_input.get('selected_usecase')

            if not usecase:
                st.error("Error: No use case is selected")
                return
            # build the graph and call it

            graph_builder=GraphBuilder(model)
            try:
                graph=graph_builder.setup_graph(usecase)
                print(user_message)
                DisplayResultStreamlit(usecase,graph,user_message).dispplay_result_on_ui()
            except Exception as e:
                st.error(f"error graph setup is failed {e}")
                return
            
        except Exception as e:
            st.error(f"Error: graph setup is failed- {e}")
            return
        

