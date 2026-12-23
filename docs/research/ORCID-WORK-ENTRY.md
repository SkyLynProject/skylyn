# ORCID 研究成果导入条目 / ORCID work entry

> 用途：把 2026-12-23 发布的技术报告添加到 **Yang, Haojun** 与 **Chen, Botao** 的 ORCID 研究成果。
> 本文件只提供经 Zenodo 记录核实的元数据与导入步骤；**未代为登录或修改任何 ORCID 账户**，写入须由本人授权完成。

## 1. 已核实元数据（来源：Zenodo API 记录 25557639）

| 字段 | 值 |
|---|---|
| DOI | `10.5281/zenodo.25557639`（https://doi.org/10.5281/zenodo.25557639） |
| 概念 DOI | `10.5281/zenodo.25557638` |
| 标题 | SkyLyn: A Rule-Grounded Architecture for Delegated Autonomy and Cooperative Game Intelligence |
| 类型 | Report（技术报告，`publication/report`） |
| 版本 | `1.0-RC3` |
| 发布日期 | 2026-12-23 |
| 出版/归档平台 | Zenodo |
| 许可 | CC BY 4.0 |
| 作者 1 | Yang, Haojun · ORCID `0000-0002-2285-0503` · SkyLyn Project |
| 作者 2 | Chen, Botao · ORCID `0009-0003-8314-3807` · SkyLyn Project |
| 项目仓库 | https://github.com/SkyLynProject/skylyn |

同目录 `SkyLyn-TR-001-zenodo-25557639.ris` 为可直接导入的 RIS 文件。

## 2. 推荐导入方式（DOI 检索，最可靠）

1. 分别用本人账户登录 ORCID（https://orcid.org/ ）：
   - Yang, Haojun：`0000-0002-2285-0503`
   - Chen, Botao：`0009-0003-8314-3807`
2. 进入 **Works → Add or import work → Search by DOI / Search and link**。
3. 输入 `10.5281/zenodo.25557639`，检索并勾选该报告。
4. 核对作者归属、标题、版本 `1.0-RC3`、日期 `2026-12-23`、类型 `Report`、DOI；确认本人 ORCID iD 已关联，再保存。
5. 若两位作者的 ORCID 均已体现在 Zenodo 记录中，可在 ORCID 的「Review added works / Claim」流程中直接认领同名条目。

**备选（RIS 导入）**：Works → Add or import work → Import from file → 上传 `SkyLyn-TR-001-zenodo-25557639.ris`，逐字段核对后保存。注意 RIS 导入常需手动补填 DOI 与 ORCID 关联，优先使用 DOI 检索方式。

## 3. 备注

- 该成果为**技术报告**，未经正式同行评审，导入时保持 `Report` 类型，不要误选 Journal article 或 Conference paper。
- Zenodo 记录中的 `code:codeRepository` 字段仍为历史命名空间 `https://github.com/HaoJun0823/skylyn`（GitHub 会自动重定向到 `SkyLynProject/skylyn`）；本仓库与 ORCID 导入材料统一使用当前官方地址 https://github.com/SkyLynProject/skylyn 。
- 若需通过 API 自动写入 ORCID，须由作者本人完成 OAuth 授权并取得 `orcid-works` 写权限；本仓库不保存任何令牌。
