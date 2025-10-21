import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, Switch } from 'react-native';
import axios from 'axios';
import { colors } from '../theme/colors';

const API_BASE = process.env.EXPO_PUBLIC_API_BASE || 'http://localhost:8000';

type Toggles = {
  scalping: boolean;
  momentum: boolean;
  breakout: boolean;
  news: boolean;
  swing: boolean;
  trend: boolean;
  mean_reversion: boolean;
};

export default function StrategiesScreen() {
  const [toggles, setToggles] = useState<Toggles | null>(null);

  const fetchToggles = async () => {
    const res = await axios.get(`${API_BASE}/strategies/toggles`);
    setToggles(res.data);
  };

  const updateToggle = async (key: keyof Toggles, value: boolean) => {
    if (!toggles) return;
    const next = { ...toggles, [key]: value };
    setToggles(next);
    await axios.put(`${API_BASE}/strategies/toggles`, next);
  };

  useEffect(() => {
    fetchToggles();
  }, []);

  if (!toggles) return <View style={styles.container}><Text style={styles.title}>Loading...</Text></View>;

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Strategies</Text>
      {Object.entries(toggles).map(([k, v]) => (
        <View key={k} style={styles.row}>
          <Text style={styles.label}>{k.replace('_',' ').toUpperCase()}</Text>
          <Switch value={v} onValueChange={(val) => updateToggle(k as keyof Toggles, val)} />
        </View>
      ))}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: colors.background, padding: 16 },
  title: { color: colors.gold, fontSize: 20, marginBottom: 12 },
  row: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', paddingVertical: 12, borderBottomColor: '#222', borderBottomWidth: 1 },
  label: { color: colors.text },
});
