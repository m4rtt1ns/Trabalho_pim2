#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_ALUNOS 100
#define MAX_NOME 100


typedef struct {
	char nome[MAX_NOME];
	float npi;
	float np2;
	float pim;
} Aluno;

void salvar_alunos(Aluno *alunos, int qtd) {
	FILE *f = fopen("alunos.txt", "w");
	if (!f) return;
	for (int i = 0; i < qtd; i++) {
		fprintf(f, "%s;%f;%f;%f\n", alunos[i].nome, alunos[i].npi, alunos[i].np2, alunos[i].pim);
	}
	fclose(f);
}

int carregar_alunos(Aluno *alunos) {
	FILE *f = fopen("alunos.txt", "r");
	int qtd = 0;
	if (!f) return 0;
	while (fscanf(f, "%99[^;];%f;%f;%f\n", alunos[qtd].nome, &alunos[qtd].npi, &alunos[qtd].np2, &alunos[qtd].pim) == 4) {
		qtd++;
		if (qtd >= MAX_ALUNOS) break;
	}
	fclose(f);
	return qtd;
}

int main() {
	Aluno alunos[MAX_ALUNOS];
	int qtd = carregar_alunos(alunos);
	int opcao;
	do {
		printf("\n--- Sistema de Cadastro de Alunos ---\n");
		printf("1. Cadastrar aluno\n");
		printf("2. Listar alunos\n");
		printf("0. Sair\n");
		printf("Escolha uma opção: ");
		scanf("%d", &opcao);
		getchar(); // Limpa o buffer
		switch(opcao) {
			case 1:
				if (qtd < MAX_ALUNOS) {
					printf("Nome: ");
					fgets(alunos[qtd].nome, MAX_NOME, stdin);
					alunos[qtd].nome[strcspn(alunos[qtd].nome, "\n")] = 0;
					printf("NPI: ");
					scanf("%f", &alunos[qtd].npi);
					printf("NP2: ");
					scanf("%f", &alunos[qtd].np2);
					printf("PIM: ");
					scanf("%f", &alunos[qtd].pim);
					getchar();
					qtd++;
					salvar_alunos(alunos, qtd);
					printf("Aluno cadastrado com sucesso!\n");
				} else {
					printf("Limite de alunos atingido!\n");
				}
				break;
			case 2:
				printf("\n--- Lista de Alunos ---\n");
				for (int i = 0; i < qtd; i++) {
					float media = (alunos[i].npi + alunos[i].np2 + alunos[i].pim) / 3.0;
					char *status = media >= 6.0 ? "Aprovado" : "Reprovado";
					printf("%d. Nome: %s | NPI: %.2f | NP2: %.2f | PIM: %.2f | Média: %.2f | %s\n", i+1, alunos[i].nome, alunos[i].npi, alunos[i].np2, alunos[i].pim, media, status);
				}
				if (qtd == 0) printf("Nenhum aluno cadastrado.\n");
				break;
			case 0:
				printf("Saindo...\n");
				break;
			default:
				printf("Opção inválida!\n");
		}
	} while(opcao != 0);
	return 0;
}
