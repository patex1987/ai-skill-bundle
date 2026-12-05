# Share documentation MCP servers with a project

Use project-scoped configuration when everyone working in a repository should have the same documentation tools. A consuming repository can commit the two files below. Codex and Claude Code use the same server names and transports, with a different configuration format for each client. The skill-bundle installer and renderer manage skills and agents separately.

This example connects Cloudflare's hosted documentation search over HTTPS and runs HashiCorp's public Terraform Registry tools locally over standard input/output. The Terraform server needs Docker and internet access to the registry. The setup needs no Cloudflare account credentials, HCP Terraform token, or Terraform CLI installation. [Cloudflare documentation server](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) · [HashiCorp server and Docker image](https://github.com/hashicorp/terraform-mcp-server) · [Terraform toolsets](https://developer.hashicorp.com/terraform/mcp-server/reference)

## 1. Add the configuration to the consuming repository

**Codex** reads `.codex/config.toml` in a trusted project. Merge these tables into the existing file if there is one. [Codex MCP configuration](https://developers.openai.com/codex/mcp/)

```toml
[mcp_servers.cloudflare_docs]
url = "https://docs.mcp.cloudflare.com/mcp"

[mcp_servers.terraform_registry]
command = "docker"
args = ["run", "-i", "--rm", "hashicorp/terraform-mcp-server@sha256:11dd418bba6003dd5777e9d0979b68de59929a155b355f338f407947e00e9d80", "--toolsets=registry"]
```

**Claude Code** reads `.mcp.json` in the project root. Merge the two entries under `mcpServers` if the project already uses this file. [Claude Code project scope](https://code.claude.com/docs/en/mcp#project-scope)

```json
{
  "mcpServers": {
    "cloudflare_docs": {
      "type": "http",
      "url": "https://docs.mcp.cloudflare.com/mcp"
    },
    "terraform_registry": {
      "type": "stdio",
      "command": "docker",
      "args": ["run", "-i", "--rm", "hashicorp/terraform-mcp-server@sha256:11dd418bba6003dd5777e9d0979b68de59929a155b355f338f407947e00e9d80", "--toolsets=registry"]
    }
  }
}
```

If the project's `.gitignore` currently excludes the entire `.codex/` directory, replace that directory rule with the following pair. Git can then track the project config while continuing to ignore generated agent files.

```gitignore
/.codex/*
!/.codex/config.toml
```

Commit the client configurations your team uses. The digest pins the exact registry image. When upgrading, pull the desired published tag and read its digest from Docker’s pull output. Update the image reference in both files together. [Published Terraform MCP image tags](https://hub.docker.com/r/hashicorp/terraform-mcp-server/tags) Keep credentials and personal approvals outside version control.

## 2. Open the project and verify both servers

1. Start Docker. Pull the pinned image once so the first client startup does not have to wait for the download.

   ```sh
   docker pull hashicorp/terraform-mcp-server@sha256:11dd418bba6003dd5777e9d0979b68de59929a155b355f338f407947e00e9d80
   ```

2. Launch `codex` or `claude` from the consuming repository. Trust the project after reviewing its files. In an interactive Claude Code session, approve the project servers when prompted.
3. Enter `/mcp` to inspect the available tools. Then ask each server a question to verify the connection end to end.

   - **Cloudflare:** “Use `cloudflare_docs` to explain how a Worker reads an object from an R2 bucket binding. Link the reference.”
   - **Terraform:** “Use `terraform_registry` to look up `cloudflare_r2_bucket` for the Cloudflare provider version pinned in this project, or use 5.28.1 as an example if there is no pin. Which arguments are required?”

If an image pull reports `not found`, check the published image tags. A successful `codex mcp add` records the command even when a preceding pull failed. If the Terraform server fails to start, check `docker info` and rerun the image pull in the same shell you use to launch the client. If a configured server is absent, confirm the repository root, project trust and the client's MCP status. A personal `codex mcp add` registration remains useful for tools you want across all repositories. A clone with project-scoped configuration already contains these two declarations.
