#!/usr/bin/env python3
"""
Validador de Contratos OpenAPI 3.2 e AsyncAPI 3.1
Conformidade com RFC 7807 e ISO/IEC 25010:2025

Uso como MCP Server:
    python contract_validator.py

Uso standalone:
    python contract_validator.py validate openapi.yaml openapi
"""

import sys
import json
import yaml
from typing import Dict, List, Tuple, Any

def validate_openapi(content: str) -> Tuple[bool, List[str]]:
    """
    Valida especificação OpenAPI 3.2.0 com conformidade 2026 e OWASP.
    
    Critérios:
    - Versão deve ser 3.2.x
    - RFC 7807 (application/problem+json) para erros
    - Definições de segurança obrigatórias
    - OperationId em todas as operações
    """
    errors = []
    warnings = []
    critical = []
    
    try:
        spec = yaml.safe_load(content)
        
        # 1. Verifica versão OpenAPI
        openapi_version = spec.get('openapi', '')
        if not openapi_version.startswith('3.2'):
            errors.append(
                f"❌ ERRO: Versão OpenAPI deve ser 3.2.x (encontrado: {openapi_version})"
            )
        
        # 2. Verifica definições de segurança (OWASP)
        components = spec.get('components', {})
        security_schemes = components.get('securitySchemes', {})
        
        if not security_schemes:
            critical.append(
                "🚨 CRÍTICO: Nenhuma definição de segurança encontrada (components.securitySchemes)"
            )
        else:
            # Valida schemes específicos
            has_bearer = any(
                scheme.get('type') == 'http' and scheme.get('scheme') == 'bearer'
                for scheme in security_schemes.values()
            )
            if not has_bearer:
                warnings.append(
                    "⚠️ AVISO: Recomendado usar Bearer Token (JWT) para autenticação"
                )
        
        # 3. Verifica RFC 7807
        has_problem_json = False
        paths = spec.get('paths', {})
        
        for path, path_item in paths.items():
            for method, operation in path_item.items():
                if method.upper() in ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']:
                    # 3a. Verifica operationId
                    if 'operationId' not in operation:
                        errors.append(
                            f"❌ {method.upper()} {path}: operationId ausente"
                        )
                    
                    # 3b. Verifica segurança por operação
                    if 'security' not in operation and 'security' not in spec:
                        warnings.append(
                            f"⚠️ {method.upper()} {path}: Sem configuração de segurança"
                        )
                    
                    # 3c. Verifica responses de erro
                    responses = operation.get('responses', {})
                    for status_code, response in responses.items():
                        if int(status_code) >= 400:
                            response_content = response.get('content', {})
                            if 'application/problem+json' in response_content:
                                has_problem_json = True
        
        if paths and not has_problem_json:
            errors.append(
                "❌ ERRO: RFC 7807 não detectada - use application/problem+json para erros HTTP"
            )
        
        # 4. Verifica schema Problem
        schemas = components.get('schemas', {})
        
        if has_problem_json and 'Problem' not in schemas:
            errors.append(
                "❌ ERRO: Schema 'Problem' ausente em components/schemas"
            )
        elif 'Problem' in schemas:
            problem_schema = schemas['Problem']
            required_fields = problem_schema.get('required', [])
            if 'type' not in required_fields or 'title' not in required_fields:
                warnings.append(
                    "⚠️ AVISO: Schema Problem deve ter 'type' e 'title' como required"
                )
        
        # 5. Verifica info básicas
        info = spec.get('info', {})
        if not info.get('version'):
            warnings.append("⚠️ AVISO: info.version ausente")
        if not info.get('title'):
            errors.append("❌ ERRO: info.title é obrigatório")
        
        # 6. Consolidação final
        all_messages = critical + errors + warnings
        has_critical_or_errors = len(critical) > 0 or len(errors) > 0
        
        return not has_critical_or_errors, all_messages
    
    except yaml.YAMLError as e:
        return False, [f"❌ ERRO: Falha ao parsear YAML: {str(e)}"]
    except Exception as e:
        return False, [f"❌ ERRO: Erro inesperado: {str(e)}"]


def validate_asyncapi(content: str) -> Tuple[bool, List[str]]:
    """
    Valida especificação AsyncAPI 3.1.0
    
    Critérios:
    - Versão deve ser 3.1.x
    - Deve ter seção 'operations' explícita
    - Channels devem estar definidos
    """
    errors = []
    warnings = []
    
    try:
        spec = yaml.safe_load(content)
        
        # Verifica versão AsyncAPI
        asyncapi_version = spec.get('asyncapi', '')
        if not asyncapi_version.startswith('3.1'):
            errors.append(
                f"Versão AsyncAPI deve ser 3.1.x (encontrado: {asyncapi_version})"
            )
        
        # Verifica operations
        if 'operations' not in spec:
            errors.append(
                "AsyncAPI 3.1 requer seção 'operations' explícita"
            )
        else:
            operations = spec['operations']
            if not operations:
                warnings.append("Seção 'operations' está vazia")
        
        # Verifica channels
        if 'channels' not in spec:
            errors.append("AsyncAPI requer seção 'channels'")
        else:
            channels = spec['channels']
            if not channels:
                warnings.append("Seção 'channels' está vazia")
        
        return len(errors) == 0, errors + warnings
    
    except yaml.YAMLError as e:
        return False, [f"Erro ao parsear YAML: {str(e)}"]
    except Exception as e:
        return False, [f"Erro inesperado: {str(e)}"]


def mcp_server_loop():
    """Loop principal do MCP Server - lê JSON do stdin"""
    for line in sys.stdin:
        try:
            msg = json.loads(line)
            
            if msg.get("method") == "validate":
                params = msg.get("params", {})
                content = params.get("content", "")
                schema_type = params.get("type", "openapi")
                
                if schema_type == "openapi":
                    is_valid, messages = validate_openapi(content)
                elif schema_type == "asyncapi":
                    is_valid, messages = validate_asyncapi(content)
                else:
                    is_valid = False
                    messages = [f"Tipo desconhecido: {schema_type}"]
                
                result = {
                    "valid": is_valid,
                    "messages": messages,
                    "schema_type": schema_type,
                    "message_count": len(messages)
                }
                
                response = {"result": result}
                print(json.dumps(response), flush=True)
        
        except json.JSONDecodeError as e:
            error_response = {
                "error": {
                    "code": -32700,
                    "message": f"Parse error: {str(e)}"
                }
            }
            print(json.dumps(error_response), flush=True)
        
        except Exception as e:
            error_response = {
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }
            print(json.dumps(error_response), flush=True)


def standalone_validate(file_path: str, schema_type: str):
    """Validação standalone para uso em linha de comando"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if schema_type == "openapi":
            is_valid, messages = validate_openapi(content)
        elif schema_type == "asyncapi":
            is_valid, messages = validate_asyncapi(content)
        else:
            print(f"❌ Tipo desconhecido: {schema_type}")
            print("Tipos válidos: openapi, asyncapi")
            sys.exit(1)
        
        print(f"\n{'='*60}")
        print(f"Validação de {schema_type.upper()}: {file_path}")
        print(f"{'='*60}\n")
        
        if is_valid:
            print("✅ VÁLIDO\n")
        else:
            print("❌ INVÁLIDO\n")
        
        if messages:
            print("Mensagens:")
            for msg in messages:
                print(f"  • {msg}")
        else:
            print("  Nenhuma mensagem")
        
        print(f"\n{'='*60}\n")
        
        sys.exit(0 if is_valid else 1)
    
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "validate":
        # Modo standalone
        file_path = sys.argv[2]
        schema_type = sys.argv[3] if len(sys.argv) > 3 else "openapi"
        standalone_validate(file_path, schema_type)
    else:
        # Modo MCP Server
        mcp_server_loop()
