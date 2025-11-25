#!/bin/bash
echo "============================================"
echo "🌱 EcoVision AI - Installation Script"
echo "============================================"
echo ""
echo "📦 Installing dependencies..."

pkg update -y && pkg upgrade -y
pkg install python -y
pkg install python-numpy python-pillow -y

echo ""
echo "✅ Installation complete!"
echo ""
echo "🚀 To run EcoVision AI:"
echo "   python main.py"
echo ""
echo "📱 Features:"
echo "   • AI Object Scanning"
echo "   • Environmental Impact Calculator"
echo "   • Arm-Optimized Performance"
echo "   • Educational Dashboard"
echo ""
echo "💚 Make a difference with every scan!"
