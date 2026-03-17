import datetime
import json
import os
import time


class Cadastro:
    def __init__(self, nome="", idade=0, sintomas="", prioridade=3, hora_entrada=None, hora_saida=None):
        self.nome = nome
        self.idade = idade
        self.sintomas = sintomas
        self.prioridade = prioridade
        self.hora_entrada = hora_entrada
        self.hora_saida = hora_saida
        self.msg = ""

    def cadastro(self):
        print("\n === CADASTRO ===\n")
        while True:
            print("\n === CADASTRO ===\n")
            self.nome = input("Nome: ")
            try:
                self.idade = int(input("Idade: "))
                if self.idade > 0:
                    break
                print("Digite uma idade positiva.\n")
            except ValueError:
                print("Digite apenas números.\n")


        self.sintomas = input("Sintomas: ").strip().lower()
        self.hora_entrada = datetime.datetime.now()
        self.calcular_prioridade()
    
    def calcular_prioridade(self):
        sintomas_urgentes = {"dor no peito", "desmaio", "sangramento"}
        sintomas_moderados = {"febre alta", "vomito", "vômito", "fratura"}

        if any(s in self.sintomas for s in sintomas_urgentes):
            self.prioridade = 1
            self.msg = "1 - URGENTE"
        elif any(s in self.sintomas for s in sintomas_moderados):
            self.prioridade = 2
            self.msg = "2 - MODERADO"
        else:
            self.prioridade = 3
            self.msg = "3 - LEVE"
            
    def __str__(self):
        return (f"Paciente {self.nome}, com idade {self.idade} com prioridade de {self.msg}, com entrada as {self.hora_entrada} \n")


class FilaPrioridade:
    def __init__(self):
        self.fila_atendimentos = []
        

    def adicionar(self, paciente):
        self.fila_atendimentos.append(paciente)  
       
        self.fila_atendimentos.sort(key=lambda p: (p.prioridade, p.hora_entrada))
        print(f" {paciente.nome} adicionado à fila!\n")

    def atender_proximo(self):
        if not self.fila_atendimentos:
            print(" Fila vazia!\n")
            return None
        paciente = self.fila_atendimentos.pop(0)  
        print(f"🏥 Atendendo: {paciente.nome}\n")
        time.sleep(2)
        paciente.hora_saida = datetime.datetime.now()
        tempo_espera = paciente.hora_saida - paciente.hora_entrada
        print(f"Paciente {paciente.nome} atendido com sucesso \n")
        print(f"tempo espera:  {tempo_espera}  \n")
        return paciente




class Historico:
    def __init__(self, caminho_arquivo="historico.json"):
        self.caminho_arquivo = caminho_arquivo
        self.registros = []
        self.carregar_do_arquivo()

    def adicionar_registro(self, paciente: Cadastro):
        hora_atendimento = datetime.datetime.now()
        hora_entrada = paciente.hora_entrada
        tempo_espera = (hora_atendimento - hora_entrada) if hora_entrada else None

        registro = {
            "nome": paciente.nome,
            "idade": paciente.idade,
            "sintomas": paciente.sintomas,
            "prioridade": paciente.prioridade,
            "classificacao": paciente.msg,
            "hora_entrada": hora_entrada.strftime("%d/%m/%Y %H:%M:%S") if hora_entrada else None,
            "hora_atendimento": hora_atendimento.strftime("%d/%m/%Y %H:%M:%S"),
            "tempo_espera_segundos": int(tempo_espera.total_seconds()) if tempo_espera else None,
            }

        self.registros.append(registro)
        self.salvar_no_arquivo()

    def ver_historico(self):
        if not self.registros:
            print("Nenhum atendimento realizado ainda.\n")
            return

        for i, r in enumerate(self.registros, start=1):
            print(f"\n--- Atendimento #{i} ---")
            print(f"Paciente: {r.get('nome')} (idade: {r.get('idade')})")
            print(f"Sintomas: {r.get('sintomas')}")
            print(f"Prioridade: {r.get('classificacao')}")
            print(f"Entrada: {r.get('hora_entrada')}")
            print(f"Atendimento: {r.get('hora_atendimento')}")
            print(f"Espera (s): {r.get('tempo_espera_segundos')}\n")

    def carregar_do_arquivo(self):
        if not os.path.exists(self.caminho_arquivo):
            self.registros = []
            return

        try:
            with open(self.caminho_arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
            self.registros = dados if isinstance(dados, list) else []
        except (json.JSONDecodeError, OSError):
            self.registros = []

    def salvar_no_arquivo(self):
        with open(self.caminho_arquivo, "w", encoding="utf-8") as f:
            json.dump(self.registros, f, ensure_ascii=False, indent=2)








class Hospital:
    def __init__(self):
        self.fila = FilaPrioridade()
        self.historico = Historico()
    
    def menu(self):
        while True:
            print("\n Bem-vindo ao Hospital BORGES \n")

            print("[1] Cadastrar novo paciente")
            print("[2] Atender próximo paciente")
            print("[3] Ver fila atual")
            print("[4] Ver histórico de atendimentos")
            print("[5] Sair\n")

            escolhido = input('escolha: ')

            if escolhido == "1":
                paciente = Cadastro()
                paciente.cadastro()
                self.fila.adicionar(paciente)
            elif escolhido == "2":   
                paciente_atendido = self.fila.atender_proximo()
                if paciente_atendido:
                    self.historico.adicionar_registro(paciente_atendido)
            elif escolhido == "3":
                print("\n=== FILA ATUAL ===")
                if not self.fila.fila_atendimentos:
                    print("Fila vazia.\n")
                else:
                    for p in self.fila.fila_atendimentos:
                        print(p)
                print()
            elif escolhido == "4":
                print("\n=== HISTÓRICO DE ATENDIMENTOS ===")
                self.historico.ver_historico()
                
            elif escolhido == "5":
                print("Saindo...\n")
                break
            else:
                print("Opção inválida.\n")


if __name__ == "__main__":
    Hospital().menu()



   




  

  