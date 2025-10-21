import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, FlatList } from 'react-native';
import axios from 'axios';
import { colors } from '../theme/colors';

const API_BASE = process.env.EXPO_PUBLIC_API_BASE || 'http://localhost:8000';

export default function DashboardScreen() {
  const [signals, setSignals] = useState<any[]>([]);

  useEffect(() => {
    const load = async () => {
      try {
        const res = await axios.get(`${API_BASE}/signals/generate`, {
          params: { symbol: 'EURUSD', timeframe: 'M15' },
        });
        setSignals(res.data);
      } catch (e) {
        // noop
      }
    };
    load();
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Live Signals</Text>
      <FlatList
        data={signals}
        keyExtractor={(item, idx) => `${item.strategy}-${idx}`}
        renderItem={({ item }) => (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>{item.strategy.toUpperCase()} - {item.symbol}</Text>
            <Text style={styles.cardText}>{item.side.toUpperCase()} · Conf: {(item.confidence * 100).toFixed(0)}%</Text>
          </View>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: colors.background, padding: 16 },
  title: { color: colors.gold, fontSize: 20, marginBottom: 12 },
  card: { backgroundColor: colors.surface, padding: 12, borderRadius: 8, marginBottom: 10 },
  cardTitle: { color: colors.text, fontWeight: '600' },
  cardText: { color: colors.muted },
});
