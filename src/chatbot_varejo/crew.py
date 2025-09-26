from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

# Importa os tools no formato BaseTool
from chatbot_varejo.tools.custom_tool import (
    CriarReclamacaoTool,
    BuscarPromocaoTool,
    AtualizarSenhaTool,
    CancelarCompraTool,
    EncaminharEmailTool
)


@CrewBase
class ChatbotVarejo():
    """ChatbotVarejo crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # =====================================
    # Definição do agente principal
    # =====================================
    @agent
    def atendente_virtual(self) -> Agent:
        return Agent(
            config=self.agents_config['atendente_virtual'],  # Lê config do agents.yaml
            verbose=True,
            tools=[
                CriarReclamacaoTool(),
                BuscarPromocaoTool(),
                AtualizarSenhaTool(),
                CancelarCompraTool(),
                EncaminharEmailTool()
            ]
        )

    # =====================================
    # Definição da task principal
    # =====================================
    @task
    def atender_cliente(self) -> Task:
        return Task(
            config=self.tasks_config['atender_cliente'],  # Lê config do tasks.yaml
        )

    # =====================================
    # Definição da Crew
    # =====================================
    @crew
    def crew(self) -> Crew:
        """Cria a crew do Chatbot de Varejo"""
        return Crew(
            agents=self.agents,   # automaticamente pega todos @agent
            tasks=self.tasks,     # automaticamente pega todos @task
            process=Process.sequential,
            verbose=True
        )
