// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import starlight from '@astrojs/starlight';

export default defineConfig({
	site: 'https://datacore-cli.dp.cd.mba',
	integrations: [
		sitemap(),
		starlight({
			title: 'Piloteye Data CLI',
			description: '从终端与 AI Agent 安全调用 Piloteye Data 工作流',
			defaultLocale: 'root',
			locales: { root: { label: '简体中文', lang: 'zh-CN' } },
			lastUpdated: true,
			favicon: '/favicon.png',
			logo: {
				src: './src/assets/datacore-logo.png',
				alt: 'Piloteye Data',
				replacesTitle: false,
			},
			customCss: ['./src/styles/custom.css'],
			social: [
				{ icon: 'external', label: '打开 Piloteye Data 平台', href: 'https://piloteyedata.dp.qifalab.cn/' },
				{ icon: 'github', label: 'GitHub', href: 'https://github.com/dptech-yb/Piloteye-cli' },
			],
			head: [
				{ tag: 'meta', attrs: { name: 'theme-color', content: '#0d1830' } },
				{ tag: 'meta', attrs: { property: 'og:title', content: 'Piloteye Data CLI' } },
				{
					tag: 'meta',
					attrs: {
						property: 'og:description',
						content: '安装 CLI 与 Agent Skills，从终端、脚本或 AI Agent 安全调用 Piloteye Data 工作流',
					},
				},
				{
					tag: 'meta',
					attrs: {
						property: 'og:image',
						content: 'https://datacore-cli.dp.cd.mba/og.png?v=piloteye-data',
					},
				},
				{ tag: 'meta', attrs: { property: 'og:type', content: 'website' } },
				{ tag: 'meta', attrs: { name: 'twitter:card', content: 'summary_large_image' } },
				{ tag: 'meta', attrs: { name: 'twitter:title', content: 'Piloteye Data CLI' } },
				{
					tag: 'meta',
					attrs: {
						name: 'twitter:description',
						content: '安装 CLI 与 Agent Skills，从终端、脚本或 AI Agent 安全调用 Piloteye Data 工作流',
					},
				},
				{
					tag: 'meta',
					attrs: {
						name: 'twitter:image',
						content: 'https://datacore-cli.dp.cd.mba/og.png?v=piloteye-data',
					},
				},
				{
					tag: 'script',
					attrs: { type: 'application/ld+json' },
					content: JSON.stringify({
						'@context': 'https://schema.org',
						'@type': 'SoftwareApplication',
						name: 'Piloteye Data CLI',
						applicationCategory: 'DeveloperApplication',
						operatingSystem: 'Windows, macOS, Linux',
						softwareVersion: '0.8.0',
						url: 'https://datacore-cli.dp.cd.mba/',
						codeRepository: 'https://github.com/dptech-yb/Piloteye-cli',
					}),
				},
			],
			editLink: {
				baseUrl: 'https://github.com/dptech-yb/Piloteye-cli/edit/main/site/',
			},
			sidebar: [
				{
					label: '开始使用',
					items: [
						{ label: '安装与快速开始', slug: 'getting-started/install' },
						{ label: '身份、授权与权限', slug: 'getting-started/authentication' },
					],
				},
				{
					label: '按场景使用',
					items: [
						{ label: '全平台能力', slug: 'workflows/platform' },
						{ label: '反馈与需求澄清', slug: 'workflows/feedback' },
						{ label: 'UniLab 回传表格', slug: 'workflows/unilab' },
						{ label: '新威通道与历史测点', slug: 'workflows/neware' },
						{ label: '第三方 Agent 接入', slug: 'agents' },
						{ label: '电导率预测迭代', slug: 'workflows/conductivity' },
					],
				},
				{
					label: '参考',
					items: [
						{ label: 'CLI 命令', slug: 'reference/commands' },
						{ label: '结构化输出', slug: 'reference/output-contract' },
						{ label: '故障恢复', slug: 'troubleshooting' },
						{ label: '安全与发布可信度', slug: 'security' },
					],
				},
				{
					label: '相关入口',
					collapsed: false,
					items: [
						{
							label: '打开 Piloteye Data 平台 ↗',
							link: 'https://piloteyedata.dp.qifalab.cn/',
							attrs: { target: '_blank', rel: 'noopener noreferrer' },
						},
						{
							label: 'GitHub 仓库 ↗',
							link: 'https://github.com/dptech-yb/Piloteye-cli',
							attrs: { target: '_blank', rel: 'noopener noreferrer' },
						},
					],
				},
			],
		}),
	],
});
