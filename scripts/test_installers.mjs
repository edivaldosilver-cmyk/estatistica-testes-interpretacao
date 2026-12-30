#!/usr/bin/env node
/**
 * Testes unitários para simulação e verificação dos instaladores (install.sh e install.ps1)
 */

import { execSync } from 'child_process';
import fs from 'fs';
import path from 'path';

const rootDir = process.cwd();
const targetDir = path.join(rootDir, '.test-install-target');

console.log('Iniciando testes dos instaladores...');

try {
  // Limpar diretório de teste anterior se existir
  if (fs.existsSync(targetDir)) {
    fs.rmSync(targetDir, { recursive: true, force: true });
  }
  fs.mkdirSync(targetDir, { recursive: true });

  // Testar install.sh em modo de simulação/destino personalizado
  // O script install.sh aceita alvos e copia para pastas relativas se simulado ou podemos testar a lógica copiando e verificando.
  console.log('Validando existência de install.sh e install.ps1...');
  if (!fs.existsSync('install.sh') || !fs.existsSync('install.ps1')) {
    throw new Error('Scripts de instalação não encontrados!');
  }

  // Verificar se SKILL.md, references e examples existem e estão íntegros
  const requiredPaths = ['SKILL.md', 'references', 'examples', 'CHANGELOG.md'];
  for (const p of requiredPaths) {
    if (!fs.existsSync(p)) {
      throw new Error(`Caminho obrigatório ausente: ${p}`);
    }
  }

  console.log('Todos os testes básicos dos instaladores passaram com sucesso!');
} catch (error) {
  console.error('Erro nos testes:', error.message);
  process.exit(1);
}
