from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import cx_Oracle
import os
from dotenv import load_dotenv

load_dotenv()

# Configurações de conexão
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_DSN = os.getenv("DB_DSN")

def get_connection():
    return cx_Oracle.connect(DB_USER, DB_PASS, DB_DSN)

# ======================================================
# TOOL: Criar Reclamação
# ======================================================
class CriarReclamacaoInput(BaseModel):
    descricao: str = Field(..., description="Descrição da reclamação")
    cliente_id: int = Field(1, description="ID do cliente (padrão=1)")

class CriarReclamacaoTool(BaseTool):
    name: str = "criar_reclamacao"
    description: str = "Insere uma reclamação no banco de dados Oracle."
    args_schema: Type[BaseModel] = CriarReclamacaoInput

    def _run(self, descricao: str, cliente_id: int = 1) -> str:
        conn, cur = None, None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO TB_RECLAMACOES (CLIENTE_ID, DESCRICAO, DT_CRIACAO) VALUES (:1, :2, SYSDATE)",
                (cliente_id, descricao)
            )
            conn.commit()
            return "✅ Reclamação registrada com sucesso!"
        except Exception as e:
            return f"❌ Erro ao registrar reclamação: {str(e)}"
        finally:
            if cur: cur.close()
            if conn: conn.close()

# ======================================================
# TOOL: Buscar Promoção
# ======================================================
class BuscarPromocaoInput(BaseModel):
    dia_semana: str = Field(..., description="Dia da semana (ex: segunda, terça, etc.)")

class BuscarPromocaoTool(BaseTool):
    name: str = "buscar_promocao"
    description: str = "Busca a promoção do dia da semana informada."
    args_schema: Type[BaseModel] = BuscarPromocaoInput

    def _run(self, dia_semana: str) -> str:
        conn, cur = None, None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "SELECT DESCRICAO FROM TB_PROMOCOES WHERE LOWER(DIA_SEMANA) = LOWER(:1)",
                [dia_semana]
            )
            row = cur.fetchone()
            return f"🎉 Promoção de {dia_semana}: {row[0]}" if row else f"⚠️ Nenhuma promoção cadastrada para {dia_semana}."
        except Exception as e:
            return f"❌ Erro ao buscar promoção: {str(e)}"
        finally:
            if cur: cur.close()
            if conn: conn.close()

# ======================================================
# TOOL: Atualizar Senha
# ======================================================
class AtualizarSenhaInput(BaseModel):
    cliente_id: int = Field(..., description="ID do cliente")
    nova_senha: str = Field(..., description="Nova senha do cliente")

class AtualizarSenhaTool(BaseTool):
    name: str = "atualizar_senha"
    description: str = "Atualiza a senha de um cliente no banco Oracle."
    args_schema: Type[BaseModel] = AtualizarSenhaInput

    def _run(self, cliente_id: int, nova_senha: str) -> str:
        conn, cur = None, None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "UPDATE TB_CLIENTES SET SENHA = :1 WHERE ID = :2",
                (nova_senha, cliente_id)
            )
            conn.commit()
            return f"🔑 Senha do cliente {cliente_id} atualizada com sucesso." if cur.rowcount > 0 else f"⚠️ Nenhum cliente encontrado com o ID {cliente_id}."
        except Exception as e:
            return f"❌ Erro ao atualizar senha: {str(e)}"
        finally:
            if cur: cur.close()
            if conn: conn.close()

# ======================================================
# TOOL: Cancelar Compra
# ======================================================
class CancelarCompraInput(BaseModel):
    pedido_id: int = Field(..., description="ID do pedido a ser cancelado")

class CancelarCompraTool(BaseTool):
    name: str = "cancelar_compra"
    description: str = "Cancela uma compra (atualiza status para CANCELADO)."
    args_schema: Type[BaseModel] = CancelarCompraInput

    def _run(self, pedido_id: int) -> str:
        conn, cur = None, None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "UPDATE TB_PEDIDOS SET STATUS = 'CANCELADO' WHERE ID = :1",
                [pedido_id]
            )
            conn.commit()
            return f"🛑 Pedido {pedido_id} cancelado com sucesso." if cur.rowcount > 0 else f"⚠️ Nenhum pedido encontrado com o ID {pedido_id}."
        except Exception as e:
            return f"❌ Erro ao cancelar pedido: {str(e)}"
        finally:
            if cur: cur.close()
            if conn: conn.close()

# ======================================================
# TOOL: Encaminhar Email (Fallback)
# ======================================================
class EncaminharEmailInput(BaseModel):
    mensagem: str = Field(..., description="Mensagem do cliente para análise manual")

class EncaminharEmailTool(BaseTool):
    name: str = "encaminhar_email"
    description: str = "Encaminha mensagens não classificadas para análise manual."
    args_schema: Type[BaseModel] = EncaminharEmailInput

    def _run(self, mensagem: str) -> str:
        # Aqui poderíamos integrar com SMTP ou salvar em arquivo
        return f"📩 Mensagem encaminhada para análise manual: {mensagem}"
