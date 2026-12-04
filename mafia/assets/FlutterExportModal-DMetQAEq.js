import{r as u,j as e}from"./vendor-react-BrgJxFZf.js";import{t as m,s as p}from"./index-Ct7mj_It.js";import{a as w,D as S,X as N,aX as C,aY as A,q as k,u as F}from"./vendor-icons-CaPrmAfY.js";import"./vendor-utils-xvhoVIS_.js";const E=({isOpen:x,onClose:f,language:o})=>{const i=m[o]||m.fa,a=o==="en",[s,b]=u.useState("pubspec.yaml"),[l,d]=u.useState(!1);if(!x)return null;const r={"pubspec.yaml":`name: mafia_host_os
description: "Professional Mafia Host OS & Real-Time Multiplayer Companion App for Flutter"
publish_to: 'none'
version: 1.0.0+1

environment:
  sdk: '>=3.0.0 <4.0.0'

dependencies:
  flutter:
    sdk: flutter
  flutter_riverpod: ^2.5.1
  mobile_scanner: ^5.1.1
  qr_flutter: ^4.1.0
  audioplayers: ^6.0.0
  http: ^1.2.1
  intl: ^0.19.0
  google_fonts: ^6.2.1
  vibration: ^2.0.0

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^3.0.0

flutter:
  uses-material-design: true
  assets:
    - assets/sounds/
`,"lib/models/mafia_models.dart":`// Mafia Host OS - Domain Models
enum GamePhase {
  LOBBY,
  DAY_DISCUSSION,
  DAY_ACCUSATION,
  DAY_DEFENSE,
  DAY_VOTING,
  DAY_LAST_WORDS,
  NIGHT,
  GAME_OVER
}

class Player {
  final String id;
  final String name;
  final String avatar;
  final String role;
  final bool isAlive;
  final bool isConnected;
  final int seatNumber;

  Player({
    required this.id,
    required this.name,
    required this.avatar,
    required this.role,
    this.isAlive = true,
    this.isConnected = true,
    this.seatNumber = 0,
  });

  factory Player.fromJson(Map<String, dynamic> json) => Player(
    id: json['id'] as String,
    name: json['name'] as String,
    avatar: json['avatar'] as String? ?? '🕵️',
    role: json['role'] as String? ?? 'CITIZEN_SIMPLE',
    isAlive: json['isAlive'] as bool? ?? true,
    isConnected: json['isConnected'] as bool? ?? true,
    seatNumber: json['seatNumber'] as int? ?? 0,
  );

  Map<String, dynamic> toJson() => {
    'id': id,
    'name': name,
    'avatar': avatar,
    'role': role,
    'isAlive': isAlive,
    'isConnected': isConnected,
    'seatNumber': seatNumber,
  };
}

class Accusation {
  final String id;
  final String accuserId;
  final String targetId;
  final int dayNumber;
  final int timestamp;

  Accusation({
    required this.id,
    required this.accuserId,
    required this.targetId,
    required this.dayNumber,
    required this.timestamp,
  });

  factory Accusation.fromJson(Map<String, dynamic> json) => Accusation(
    id: json['id'] as String,
    accuserId: json['accuserId'] as String,
    targetId: json['targetId'] as String,
    dayNumber: json['dayNumber'] as int? ?? 1,
    timestamp: json['timestamp'] as int? ?? DateTime.now().millisecondsSinceEpoch,
  );
}
`,"lib/widgets/matrix_network_painter.dart":`import 'dart:math';
import 'package:flutter/material.dart';
import '../models/mafia_models.dart';

class MatrixNetworkPainter extends CustomPainter {
  final List<Player> players;
  final List<Accusation> accusations;
  final String? selectedPlayerId;

  MatrixNetworkPainter({
    required this.players,
    required this.accusations,
    this.selectedPlayerId,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final radius = min(size.width, size.height) * 0.38;

    final nodePositions = <String, Offset>{};
    for (int i = 0; i < players.length; i++) {
      final angle = (i / players.length) * 2 * pi - pi / 2;
      final pos = Offset(
        center.dx + radius * cos(angle),
        center.dy + radius * sin(angle),
      );
      nodePositions[players[i].id] = pos;
    }

    // Draw Directed Red Accusation Arrows
    for (final acc in accusations) {
      final from = nodePositions[acc.accuserId];
      final to = nodePositions[acc.targetId];
      if (from != null && to != null) {
        final paint = Paint()
          ..color = const Color(0xFFE11D48)
          ..strokeWidth = 2.5
          ..style = PaintingStyle.stroke;

        canvas.drawLine(from, to, paint);
      }
    }

    // Draw Player Nodes
    for (final p in players) {
      final pos = nodePositions[p.id];
      if (pos == null) continue;

      final nodePaint = Paint()
        ..color = p.id == selectedPlayerId ? Colors.cyan : const Color(0xFF1E293B)
        ..style = PaintingStyle.fill;

      canvas.drawCircle(pos, 20, nodePaint);
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => true;
}
`,"lib/main.dart":`import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'views/lobby_view.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const ProviderScope(child: MafiaHostApp()));
}

class MafiaHostApp extends StatelessWidget {
  const MafiaHostApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Mafia Host OS',
      debugShowCheckedModeBanner: false,
      theme: ThemeData.dark().copyWith(
        scaffoldBackgroundColor: const Color(0xFF0A0A0A),
        primaryColor: const Color(0xFFE11D48),
        colorScheme: const ColorScheme.dark(
          primary: Color(0xFFE11D48),
          secondary: Color(0xFFF59E0B),
          surface: Color(0xFF171717),
        ),
      ),
      home: const LobbyView(),
    );
  }
}
`},h=()=>{navigator.clipboard.writeText(r[s]||""),d(!0),p.playTick(),setTimeout(()=>d(!1),2e3)},g=()=>{const t=Object.entries(r).map(([j,y])=>`// ===============================
// FILE: ${j}
// ===============================

${y}`).join(`


`),v=new Blob([t],{type:"text/plain;charset=utf-8"}),c=URL.createObjectURL(v),n=document.createElement("a");n.href=c,n.download="mafia_host_os_flutter_bundle.dart",n.click(),URL.revokeObjectURL(c),p.playGong()};return e.jsx("div",{className:"fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/85 backdrop-blur-md animate-in fade-in duration-150",children:e.jsxs("div",{className:"bg-neutral-900 border border-blue-500/40 rounded-3xl w-full max-w-4xl overflow-hidden shadow-2xl flex flex-col max-h-[85vh]",children:[e.jsxs("div",{className:"flex items-center justify-between px-6 py-4 border-b border-neutral-800 bg-neutral-950/80",children:[e.jsxs("div",{className:"flex items-center gap-3",children:[e.jsx("div",{className:"w-10 h-10 rounded-xl bg-blue-500/20 text-blue-400 flex items-center justify-center border border-blue-500/30",children:e.jsx(w,{className:"w-5 h-5"})}),e.jsxs("div",{children:[e.jsxs("h3",{className:"font-extrabold text-white text-base sm:text-lg flex items-center gap-2",children:[e.jsx("span",{children:i.exportMobile}),e.jsx("span",{className:"text-xs px-2 py-0.5 rounded-full bg-blue-500/20 text-blue-300 font-bold border border-blue-500/30",children:"Flutter 3.x / Riverpod"})]}),e.jsx("p",{className:"text-xs text-neutral-400",children:a?"Complete components and source code of Flutter companion project for Android & iOS":"کامپوننت‌ها و سورس‌کد کامل پروژه فلاتر برای اندروید و iOS"})]})]}),e.jsxs("div",{className:"flex items-center gap-2",children:[e.jsxs("button",{onClick:g,className:"flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-bold transition-all shadow-md cursor-pointer",children:[e.jsx(S,{className:"w-3.5 h-3.5"}),e.jsx("span",{children:a?"Download Flutter Bundle (.dart)":"دانلود باندل فلاتر (.dart)"})]}),e.jsx("button",{onClick:f,className:"p-1.5 text-neutral-400 hover:text-white rounded-lg hover:bg-neutral-800 cursor-pointer",children:e.jsx(N,{className:"w-5 h-5"})})]})]}),e.jsxs("div",{className:"grid grid-cols-1 md:grid-cols-12 gap-0 flex-1 overflow-hidden",children:[e.jsxs("div",{className:"md:col-span-4 bg-neutral-950 p-4 border-l border-neutral-800 space-y-2 overflow-y-auto",children:[e.jsxs("div",{className:"text-[11px] font-bold text-neutral-400 uppercase tracking-wider mb-2 flex items-center gap-1",children:[e.jsx(C,{className:"w-3.5 h-3.5 text-blue-400"}),e.jsx("span",{children:a?"Flutter Package Structure:":"ساختار پکیج فلاتر:"})]}),Object.keys(r).map(t=>e.jsxs("button",{onClick:()=>b(t),className:`w-full ${a?"text-left":"text-right"} px-3 py-2 rounded-xl text-xs font-mono font-medium transition-all flex items-center gap-2 cursor-pointer ${s===t?"bg-blue-950/60 text-blue-300 border border-blue-500/40":"text-neutral-400 hover:bg-neutral-900 hover:text-neutral-200"}`,children:[e.jsx(A,{className:"w-3.5 h-3.5 text-blue-400 shrink-0"}),e.jsx("span",{className:"truncate",children:t})]},t))]}),e.jsxs("div",{className:"md:col-span-8 bg-neutral-900/90 flex flex-col overflow-hidden",children:[e.jsxs("div",{className:"flex items-center justify-between px-4 py-2 bg-neutral-950/80 border-b border-neutral-800",children:[e.jsx("span",{className:"text-xs font-mono text-neutral-300 font-bold",children:s}),e.jsxs("button",{onClick:h,className:"flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-neutral-800 hover:bg-neutral-700 text-neutral-200 text-xs font-bold transition-colors",children:[l?e.jsx(k,{className:"w-3.5 h-3.5 text-emerald-400"}):e.jsx(F,{className:"w-3.5 h-3.5"}),e.jsx("span",{children:l?i.codeCopied:i.copyFlutterCode})]})]}),e.jsx("pre",{className:"p-4 text-xs font-mono text-blue-200 bg-neutral-950/90 flex-1 overflow-auto leading-relaxed select-text ltr",children:e.jsx("code",{children:r[s]})})]})]})]})})};export{E as FlutterExportModal};
