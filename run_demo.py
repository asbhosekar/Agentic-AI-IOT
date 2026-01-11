
from agent import graph
from langchain_core.messages import HumanMessage
print("**** Welcome to the world of Agentic IOT ****")
print("Enter your command to operate fan : ")
command=input(); #Turn on the fan and set speed to 1 for device 3c84275783dc
result = graph.invoke({
    "messages": [HumanMessage(content=command)]
})
print(result)
