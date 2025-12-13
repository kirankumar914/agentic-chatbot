from langgraph.graph import StateGraph
from src.langgraphagenticai.state.state import State
from langgraph.graph import START,END
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.tools.search_tool import get_tools,create_tool_node
from langgraph.prebuilt import tools_condition
from src.langgraphagenticai.nodes.chatbot_with_websearch_node import ChatbotWithToolNode
from src.langgraphagenticai.nodes.ai_news_node import AINewsNode

class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)

    def basic_chatbot_build_graph(self):
        """
        builds a basic chatbot graph using LangGraph.
        This method initialises the basic chatbot node using the 'BasicChatBotNode' class 
        and integrate into the graph . The chatbot node is set as both entry and exit point of the graph

        Docstring for basic_chatbot_build_graph
        
        :param self: Description
        """
        self.basic_chatbot_node=BasicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)


    def chatbot_with_tool_search(self):
        """
        Builds an advanced chatbot graph with tool integration.
        This method creates a chatbot graph which includes both chatbot node and tool node.
        it defines tools,initialize the tools with chatbot capabilities, and sets up conditional and direct edges between nodes.
        The chatbot node is the entry point.
        """

        tools=get_tools()
        tool_node=create_tool_node(tools)
        # initialise the llm here
        llm=self.llm

        #define the chatbot node

        obj_chatbotWithSearchTool=ChatbotWithToolNode(llm)
        chatbot_node=obj_chatbotWithSearchTool.create_chatbot(tools)

        # add nodes

        self.graph_builder.add_node("chatbot",chatbot_node)
        self.graph_builder.add_node("tools",tool_node)

        # add edges and conditional edges
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_conditional_edges("chatbot",tools_condition)
        self.graph_builder.add_edge("tools","chatbot")


    def ai_news_builder_graph(self):

        ai_news_node=AINewsNode(self.llm)

        ## add nodes
        self.graph_builder.add_node("fetch_news",ai_news_node.fetch_news)
        self.graph_builder.add_node("summarize_news",ai_news_node.summarize_news)
        self.graph_builder.add_node("save_result",ai_news_node.save_result)

        # add edges
        self.graph_builder.set_entry_point("fetch_news")
        self.graph_builder.add_edge("fetch_news","summarize_news")
        self.graph_builder.add_edge("summarize_news","save_result")
        self.graph_builder.add_edge("save_result",END)


    def setup_graph(self,usecase:str):
        """
        sets up the graph for selected use case.
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        if usecase == "Chatbot with WebTool":
            self.chatbot_with_tool_search()
        if usecase == "AI News":
            self.ai_news_builder_graph()

        return self.graph_builder.compile()