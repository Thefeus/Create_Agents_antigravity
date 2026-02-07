# Auth Agent

## 📋 Descrição
Agente responsável por autenticação segura em 2 fases (SMS/Token e Reconhecimento Facial), gestão de sessões e detecção de tentativas de invasão.

## 🎯 Responsabilidades

### 1. Autenticação SMS/Token (Fase 1)
- Geração de tokens de 6 dígitos
- Validação com TTL de 10 minutos
- Máximo de 3 tentativas
- Bloqueio automático após falhas

### 2. Reconhecimento Facial (Fase 2)
- Integração com APIs biométricas
- Criptografia AES-256 de dados faciais
- Fallback automático para SMS
- Liveness detection (anti-spoofing)

### 3. Gestão de Sessões
- Tokens JWT com expiração
- Timeout configurável (2 horas padrão)
- Revogação de sessões comprometidas
- Multi-device support

### 4. Detecção de Intrusão
- Monitoramento de tentativas falhadas
- Bloqueio temporário (15 minutos)
- Alertas de segurança
- Análise de padrões suspeitos

## 🔧 Fase 1: SMS/Token

### Fluxo de Autenticação
```
1. Usuário informa telefone
2. Auth Agent gera token de 6 dígitos
3. Notification Agent envia SMS
4. Usuário recebe e informa token
5. Auth Agent valida token
6. Se válido: cria sessão JWT
7. Se inválido: incrementa tentativas
```

### Geração de Token
```javascript
function gerarToken() {
  return Math.floor(100000 + Math.random() * 900000).toString();
}

async function criarTokenAutenticacao(telefone) {
  const token = gerarToken();
  
  await redis.setex(
    `auth:token:${telefone}`,
    600, // 10 minutos
    JSON.stringify({
      token: token,
      tentativas: 0,
      criado_em: Date.now()
    })
  );
  
  return token;
}
```

### Validação
```javascript
async function validarToken(telefone, tokenInformado) {
  const dados = await redis.get(`auth:token:${telefone}`);
  
  if (!dados) {
    return { valido: false, motivo: 'token_expirado' };
  }
  
  const { token, tentativas } = JSON.parse(dados);
  
  if (tentativas >= 3) {
    await bloquearTemporariamente(telefone);
    return { valido: false, motivo: 'bloqueado' };
  }
  
  if (token === tokenInformado) {
    await redis.del(`auth:token:${telefone}`);
    return { valido: true };
  }
  
  await incrementarTentativas(telefone);
  return { valido: false, motivo: 'token_incorreto' };
}
```

## 🔐 Fase 2: Reconhecimento Facial

### Cadastro de Biometria
```javascript
async function cadastrarBiometria(usuario_id, foto_base64) {
  // Integração com API de reconhecimento facial
  const response = await faceAPI.registrar({
    pessoa_id: usuario_id,
    imagem: foto_base64
  });
  
  // Criptografa dados biométricos
  const dadosCriptografados = encrypt(response.face_data, AES_KEY);
  
  await database.biometria_facial.insert({
    usuario_id: usuario_id,
    face_data: dadosCriptografados,
    algoritmo: 'AES-256',
    created_at: new Date()
  });
  
  return { sucesso: true };
}
```

### Autenticação Facial
```javascript
async function autenticarFacial(usuario_id, foto_base64) {
  // Busca dados faciais
  const biometria = await database.biometria_facial.findOne({ usuario_id });
  
  if (!biometria) {
    return { autenticado: false, motivo: 'biometria_nao_cadastrada' };
  }
  
  // Descriptografa
  const faceData = decrypt(biometria.face_data, AES_KEY);
  
  // Compara com API
  const resultado = await faceAPI.comparar({
    face_cadastrada: faceData,
    face_tentativa: foto_base64
  });
  
  if (resultado.confianca >= 0.95) {
    return { autenticado: true, confianca: resultado.confianca };
  }
  
  return { autenticado: false, motivo: 'rosto_nao_reconhecido' };
}
```

## 📊 Métricas
- Taxa de sucesso de autenticação
- Tentativas falhadas por usuário
- Tempo médio de autenticação
- Uso de fallback (facial → SMS)
