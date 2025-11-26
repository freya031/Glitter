#!/bin/bash

echo "🚀 GlitterAI - Vercel 静态部署脚本"
echo "=================================="
echo ""

# 检查是否安装了 Vercel CLI
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI 未安装"
    echo "📦 正在安装 Vercel CLI..."
    npm install -g vercel
    echo "✅ Vercel CLI 安装完成"
    echo ""
fi

# 进入前端目录
cd frontend

echo "📁 当前目录: $(pwd)"
echo ""

# 检查环境变量
if [ -f .env.local ]; then
    echo "⚠️  检测到 .env.local 文件"
    if grep -q "NEXT_PUBLIC_API_URL=http" .env.local 2>/dev/null; then
        echo "❌ 警告：发现后端 API URL 配置！"
        echo "   这会导致使用动态 API 而不是静态数据"
        echo ""
        read -p "   是否继续？(y/N) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            echo "❌ 部署已取消"
            exit 1
        fi
    fi
fi

echo "✅ 配置检查通过 - 将使用静态数据"
echo ""

# 询问部署类型
echo "选择部署类型："
echo "1) 预览部署 (Preview)"
echo "2) 生产部署 (Production)"
read -p "请选择 (1/2): " choice

case $choice in
    1)
        echo ""
        echo "🔄 开始预览部署..."
        vercel
        ;;
    2)
        echo ""
        echo "🚀 开始生产部署..."
        vercel --prod
        ;;
    *)
        echo "❌ 无效选择"
        exit 1
        ;;
esac

echo ""
echo "✅ 部署完成！"
echo ""
echo "📝 提示："
echo "   - 确保在 Vercel 项目设置中没有设置 NEXT_PUBLIC_API_URL"
echo "   - 访问您的部署 URL 验证网站"
echo "   - 检查浏览器控制台应显示：[API] Using STATIC data source"
echo ""
