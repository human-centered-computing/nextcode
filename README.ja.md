[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextCode

![二人がローカルの修正スケッチと公開済みの記録帳を見比べています。](assets/module-cover.jpg)

[ワークフローとアルゴリズム（英語）](docs/WORKFLOW.md)

英語が文書の正本かつ既定の言語です。翻訳でもコマンドやパスは変更しません。

> このページは英語の正本 README の概要です。コマンド、操作手順、その他の技術的な詳細は英語版にあります。 [詳細文書とリンク（英語）](README.md).

## 目的

ベンダーに依存しない NextLife のソースコード・版管理コンポーネントです。最初の稼働バックエンドは GitHub で、ローカルサービスは継続性と将来の統合を支えます。

## 範囲と境界

独立リポジトリ、Git 履歴、ブランチ、タグ、PR、レビュー証跡、リリースメタデータを対象にします。パイロットは検証済みのコードスナップショットを取り込み、Docker 上の非公開 Forgejo を利用します。同期では分岐した履歴を保持し、競合を明示的に解決してから統合します。アクセス制御を維持し、承認済みリリースだけを公開します。

## 状況

NextLife メニューに統合したローカル試行があり、NextID による管理者アクセスは確認済みです。本番展開と、ソフトウェア開発基盤の完全なオフライン稼働は未検証です。

## 関連リポジトリとモジュール

- [元の仕様](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextCode/README.md)
- [計画と分析](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCode)
- [ローカライズ方針](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md#10-multilingual-and-universal-design)
- [NextCode](https://github.com/human-centered-computing/nextcode)
- [Framework リポジトリ一覧](https://github.com/human-centered-computing/nextlife-framework/blob/main/README.md)
- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper)
- [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextDeveloper/README.md)
- [NextID](https://github.com/human-centered-computing/nextid)
- [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextID/README.md)
- [NextRole](https://github.com/human-centered-computing/nextrole)
- [Framework specification](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextRole/README.md)
- [factory architecture](https://github.com/human-centered-computing/nextlife-framework/blob/main/docs/software-factory-architecture.md)
- [operations, commands and limitations](docs/OPERATIONS.md)
- [import status](docs/import-status.json)
- [NextOpenSource/Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core)
- [Deployment guide](docs/DEPLOYMENT.md)
