#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const PROJECT_ROOT = process.cwd();
const TARGET_DIR = path.join(PROJECT_ROOT, '.agent');
const PACKAGE_ROOT = path.resolve(__dirname, '..');
const SOURCE_AGENT_DIR = path.join(PACKAGE_ROOT, '.agent');

console.log(`\n🌌 AffexAI Antigravity Nexus Installer`);
console.log(`=========================================\n`);

// 1. Check if .agent already exists
if (fs.existsSync(TARGET_DIR)) {
  console.log(`⚠️  Warning: An '.agent' directory already exists in this project.`);
  console.log(`   Path: ${TARGET_DIR}`);
  console.log(`   To overwrite, please remove it manually first: rm -rf .agent\n`);
  process.exit(1);
}

// 2. Clone/Copy logic
try {
  console.log(`📦 Installing AffexAI Agent System...`);
  
  // Create .agent directory
  fs.mkdirSync(TARGET_DIR, { recursive: true });

  // Copy contents from the package to the target
  // We use cp -R for recursive copy. On Windows this might need adjustment, but for Mac/Linux this is standard.
  // Using node's fs.cpSync is better for cross-platform compatibility (Node v16.7+)
  if (fs.cpSync) {
      fs.cpSync(SOURCE_AGENT_DIR, TARGET_DIR, { recursive: true });
  } else {
      // Fallback for older node versions
      execSync(`cp -R "${SOURCE_AGENT_DIR}/." "${TARGET_DIR}/"`);
  }

  console.log(`✅ Successfully installed to ./.agent`);
  console.log(`\n🚀 Optimization Complete!`);
  console.log(`   You can now use commands like '/plan', '/debug' or ask your agent to use specific skills.`);
  console.log(`   Total Skills Available: 2,600+`);

} catch (error) {
  console.error(`❌ Error installing AffexAI Nexus:`, error.message);
  process.exit(1);
}
