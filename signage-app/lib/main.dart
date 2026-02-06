import 'package:flutter/material.dart';

void main() {
  runApp(const SignageApp());
}

class SignageApp extends StatelessWidget {
  const SignageApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Masjid Signage',
      theme: ThemeData.dark().copyWith(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF0F766E), brightness: Brightness.dark),
      ),
      home: const SignageScreen(),
    );
  }
}

class SignageScreen extends StatelessWidget {
  const SignageScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(colors: [Color(0xFF0F766E), Color(0xFF115E59)]),
        ),
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text('Masjid Noor', style: TextStyle(fontSize: 36, fontWeight: FontWeight.bold)),
              const SizedBox(height: 16),
              Expanded(
                child: Row(
                  children: [
                    Expanded(
                      child: _Panel(
                        title: 'Prayer Times',
                        items: const [
                          'Fajr 05:10 / Iqamah 05:30',
                          'Dhuhr 12:30 / Iqamah 13:00',
                          'Asr 15:45 / Iqamah 16:15',
                          'Maghrib 18:21 / Iqamah 18:30',
                          'Isha 19:45 / Iqamah 20:00',
                        ],
                      ),
                    ),
                    const SizedBox(width: 16),
                    Expanded(
                      child: _Panel(
                        title: 'Announcements',
                        items: const [
                          'Community iftar every Saturday',
                          'Youth circle Friday 8 PM',
                          'Donate for Ramadan baskets',
                        ],
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 16),
              const Text('Next Prayer: Dhuhr in 01:12:34', style: TextStyle(fontSize: 24)),
            ],
          ),
        ),
      ),
    );
  }
}

class _Panel extends StatelessWidget {
  final String title;
  final List<String> items;

  const _Panel({required this.title, required this.items});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.black.withOpacity(0.3),
        borderRadius: BorderRadius.circular(16),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: const TextStyle(fontSize: 24, fontWeight: FontWeight.bold)),
          const SizedBox(height: 12),
          for (final item in items) ...[
            Text(item, style: const TextStyle(fontSize: 18)),
            const SizedBox(height: 8),
          ]
        ],
      ),
    );
  }
}
