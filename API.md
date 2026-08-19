# 📖 Documentação da API - Frota SENAI

Base URL: `http://localhost:8000/api/`

## 🔐 Autenticação

Todas as rotas (exceto login/refresh) requerem o header:
```
Authorization: Bearer <access_token>
```

### 1. Login
```http
POST /api/usuarios/login/
Content-Type: application/json

{
  "matricula": "12345",
  "password": "senha123"
}

# Resposta:
{
  "refresh": "eyJ0...",
  "access": "eyJ0..."
}
```

### 2. Refresh Token
```http
POST /api/usuarios/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0..."
}
```

### 3. Perfil do Usuário
```http
GET /api/usuarios/perfil/
Authorization: Bearer <token>
```

---

## 👤 Usuários (Admin)

### Listar/Criar Usuários
```http
GET  /api/usuarios/
POST /api/usuarios/
```

**POST Body:**
```json
{
  "matricula": "12345",
  "nome": "João Silva",
  "email": "joao@senai.br",
  "telefone": "(11) 99999-9999",
  "setor": "TI",
  "password": "senha123",
  "is_admin": false,
  "is_active": true
}
```

### Detalhes/Editar/Remover Usuário
```http
GET    /api/usuarios/<id>/
PATCH  /api/usuarios/<id>/
DELETE /api/usuarios/<id>/
```

---

## 🚗 Veículos

### Listar/Criar Veículos
```http
GET  /api/veiculos/
POST /api/veiculos/
```

**Filtros:** `?status=disponivel&marca=Ford&search=ABC`

**POST Body:**
```json
{
  "placa": "ABC-1234",
  "modelo": "Onix",
  "marca": "Chevrolet",
  "ano": 2023,
  "cor": "Prata",
  "tipo_combustivel": "flex",
  "capacidade": 5,
  "status": "disponivel"
}
```

### Detalhes/Editar/Remover Veículo
```http
GET    /api/veiculos/<id>/
PUT    /api/veiculos/<id>/
PATCH  /api/veiculos/<id>/
DELETE /api/veiculos/<id>/
```

---

## 📋 Reservas

### Listar/Criar Reservas
```http
GET  /api/reservas/
POST /api/reservas/
```

**Filtros:** `?status=pendente&veiculo=1`

**POST Body:**
```json
{
  "veiculo": 1,
  "data_inicio": "2026-08-20T08:00:00-03:00",
  "data_fim": "2026-08-20T18:00:00-03:00",
  "motivo": "Visita técnica à unidade de Sorocaba",
  "destino": "Sorocaba - SP",
  "passageiros": 3
}
```

### Detalhes/Editar/Cancelar Reserva
```http
GET    /api/reservas/<id>/
PATCH  /api/reservas/<id>/
DELETE /api/reservas/<id>/
```

### Aprovar/Negar Reserva (Admin)
```http
PATCH /api/reservas/<id>/aprovar/

Body:
{
  "status": "aprovada",
  "observacao_admin": "Aprovado! Retire na garagem às 8h."
}
# ou
{
  "status": "negada",
  "observacao_admin": "Veículo indisponível neste horário."
}
```

### Iniciar Reserva (Check-in)
```http
POST /api/reservas/<id>/iniciar/
```

### Finalizar Reserva (Check-out)
```http
POST /api/reservas/<id>/finalizar/
```

---

## 📸 Vistorias

### Listar/Criar Vistorias
```http
GET  /api/vistorias/
POST /api/vistorias/
```

**POST Body:**
```json
{
  "reserva": 1,
  "tipo": "checkin",
  "observacoes": "Veículo em bom estado."
}
```

### Detalhes da Vistoria
```http
GET /api/vistorias/<id>/
```

### Upload de Fotos (Múltiplas)
```http
POST /api/vistorias/<vistoria_id>/upload-fotos/
Content-Type: multipart/form-data

fotos[]: <arquivo1.jpg>
fotos[]: <arquivo2.jpg>
descricoes[]: frente
descricoes[]: tras
observacoes[]: Sem avarias
observacoes[]: Parachoque levemente arranhado
```

**Limite: 5 fotos por vistoria.**

### Listar Fotos
```http
GET /api/vistorias/fotos/
```

### Remover Foto
```http
DELETE /api/vistorias/fotos/<id>/
```

---

## 🔄 Fluxo Completo

```
1. Admin cria usuário no Django Admin
2. Funcionário faz login → recebe JWT token
3. Funcionário lista veículos disponíveis
4. Funcionário cria reserva (status: pendente)
5. Admin vê reserva pendente e aprova/neg
6. Se aprovada → veículo fica "em_uso"
7. No dia, funcionário faz check-in:
   - Cria vistoria tipo "checkin"
   - Upload de 5 fotos
   - Inicia reserva (status: em_andamento)
8. Na devolução, funcionário faz check-out:
   - Cria vistoria tipo "checkout"
   - Upload de 5 fotos
   - Finaliza reserva (status: concluida)
   - Veículo volta a "disponivel"
```
