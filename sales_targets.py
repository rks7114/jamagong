#!/usr/bin/env python3
"""
판매 목표 설정 및 추적 시스템
KPI, 마일스톤, 인센티브 자동화
"""

import json
from datetime import datetime, timedelta
from pathlib import Path

class SalesTargetAgent:
    """판매 목표 설정 및 추적 에이전트"""

    def __init__(self):
        self.project_root = Path("/home/user/jamagong")
        self.output_dir = self.project_root / "automation_output"
        self.output_dir.mkdir(exist_ok=True)

        self.book_title = "부적을 태우고 데이터를 켜다"
        self.base_price = 9900
        self.launch_date = datetime.now() + timedelta(days=7)  # 일주일 후 출시

    def create_quarterly_targets(self):
        """분기별 판매 목표"""
        targets = {
            "title": "《부적을 태우고 데이터를 켜다》 분기별 판매 목표",
            "created_at": datetime.now().isoformat(),
            "launch_date": self.launch_date.strftime("%Y-%m-%d"),

            "q1_targets": {
                "period": f"2026-08 ~ 2026-10",
                "primary_goal": "론칭 성공 및 기초 판매층 확보",
                "target_units": 5000,
                "target_revenue": 49500000,
                "net_revenue": 34650000,

                "milestones": {
                    "month_1": {
                        "goal": "빠른 론칭 및 초기 모멘텀",
                        "target_units": 1500,
                        "target_revenue": 14850000,
                        "channels": {
                            "kyobo": 450,
                            "ridi": 400,
                            "yes24": 350,
                            "aladin": 300
                        },
                        "key_activities": [
                            "4대 플랫폼 동시 출시",
                            "인플루언서 협력 (5-10명)",
                            "초기 프로모션 (6,900원)",
                            "SNS 집중 마케팅"
                        ]
                    },
                    "month_2": {
                        "goal": "마케팅 확대 및 판매 가속",
                        "target_units": 2000,
                        "target_revenue": 20000000,
                        "channels": {
                            "kyobo": 700,
                            "ridi": 600,
                            "yes24": 500,
                            "aladin": 200
                        },
                        "key_activities": [
                            "광고 예산 확대 (100K/일)",
                            "리뷰 기반 입소문",
                            "기도용품 연계 출시",
                            "YouTube 콘텐츠 확대"
                        ]
                    },
                    "month_3": {
                        "goal": "안정적 성장 및 재구매 유도",
                        "target_units": 1500,
                        "target_revenue": 14650000,
                        "channels": {
                            "kyobo": 600,
                            "ridi": 450,
                            "yes24": 300,
                            "aladin": 150
                        },
                        "key_activities": [
                            "이메일 마케팅 강화",
                            "독자 커뮤니티 구축",
                            "다음 권 프리뷰",
                            "신규 채널 추가"
                        ]
                    }
                }
            },

            "h2_targets": {
                "period": "2026-11 ~ 2026-12",
                "primary_goal": "연말 성수기 활용 및 연간 목표 달성",
                "target_units": 3000,
                "target_revenue": 36000000,
                "net_revenue": 25200000,
                "strategy": "선물용 프로모션 + 연말 대할인"
            },

            "annual_total": {
                "target_units": 8000,
                "target_revenue": 85500000,
                "net_revenue": 59850000,
                "average_selling_price": 10687.50
            }
        }

        return targets

    def create_kpi_dashboard(self):
        """KPI 대시보드"""
        kpi = {
            "title": "판매 성과 KPI 대시보드",
            "update_frequency": "일일",
            "base_kpis": [
                {
                    "kpi": "총 판매량",
                    "unit": "부",
                    "target_q1": 5000,
                    "tracking_method": "플랫폼별 API + 수동 확인",
                    "weight": 30,
                    "alert_threshold": 0.8  # 목표의 80% 이하 시 경고
                },
                {
                    "kpi": "총 매출액",
                    "unit": "원",
                    "target_q1": 49500000,
                    "tracking_method": "정산액 합계",
                    "weight": 30
                },
                {
                    "kpi": "채널 다양성",
                    "unit": "점수",
                    "target": 4,  # 4개 채널 균형
                    "metric": "4대 채널 판매 비중",
                    "ideal_distribution": {
                        "kyobo": 0.35,
                        "ridi": 0.30,
                        "yes24": 0.20,
                        "aladin": 0.15
                    }
                },
                {
                    "kpi": "고객 리뷰 평점",
                    "unit": "점",
                    "target": 4.5,
                    "min_reviews": 50,
                    "tracking_method": "플랫폼별 평점 수집"
                },
                {
                    "kpi": "웹사이트 전환율",
                    "unit": "%",
                    "target": 2.5,
                    "baseline": 0.5,
                    "tracking_method": "Google Analytics"
                }
            ],

            "secondary_kpis": [
                {
                    "kpi": "광고 ROI",
                    "unit": "%",
                    "target": 300,  # 300% (1원 광고 → 3원 판매)
                    "alert_if_below": 200
                },
                {
                    "kpi": "SNS 도달",
                    "unit": "명",
                    "target": 100000,
                    "main_channel": "Instagram"
                },
                {
                    "kpi": "이메일 구독자",
                    "unit": "명",
                    "target": 5000,
                    "open_rate_target": 0.25
                },
                {
                    "kpi": "재구매율",
                    "unit": "%",
                    "target": 15,
                    "tracked_from": "month_2"
                }
            ]
        }

        return kpi

    def create_milestone_tracking(self):
        """마일스톤 추적"""
        milestones = {
            "title": "판매 마일스톤 및 이벤트",
            "tracking_start": datetime.now().isoformat(),

            "critical_milestones": [
                {
                    "milestone": "공식 출시",
                    "date": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d"),
                    "dependencies": [
                        "플랫폼 승인 4/4 완료",
                        "표지 및 메타데이터 최종 검수",
                        "론칭 PR 준비"
                    ],
                    "success_criteria": "4개 채널 동시 판매 시작",
                    "impact": "브랜드 론칭"
                },
                {
                    "milestone": "100만원 달성",
                    "estimated_date": (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d"),
                    "expected_units": 130,  # 9,900원 기준
                    "key_activities": "초기 프로모 + SNS 마케팅",
                    "impact": "초기 성공 신호"
                },
                {
                    "milestone": "1,000만원 달성",
                    "estimated_date": (datetime.now() + timedelta(days=45)).strftime("%Y-%m-%d"),
                    "expected_units": 1000,
                    "key_activities": "플랫폼 알고리즘 진입",
                    "impact": "추천 가시성 증대"
                },
                {
                    "milestone": "5,000부 판매",
                    "estimated_date": (datetime.now() + timedelta(days=90)).strftime("%Y-%m-%d"),
                    "revenue": 49500000,
                    "key_activities": "광고 + 리뷰 입소문",
                    "impact": "베스트셀러 진입 가능"
                }
            ],

            "promotional_milestones": [
                {
                    "event": "론칭 프로모션",
                    "duration": "2주",
                    "discount": "30% (9,900원 → 6,900원)",
                    "target_impact": "초기 200-300부 판매"
                },
                {
                    "event": "한달 기념 이벤트",
                    "date": (datetime.now() + timedelta(days=37)).strftime("%Y-%m-%d"),
                    "promotion": "10% 추가 할인 + 사찰 순례 가이드 무료",
                    "target_impact": "100-150부 추가 판매"
                },
                {
                    "event": "3달 기념 세일",
                    "date": (datetime.now() + timedelta(days=97)).strftime("%Y-%m-%d"),
                    "promotion": "봄 시즌 특가 + 번들 판매",
                    "target_impact": "200-300부 판매"
                }
            ]
        }

        return milestones

    def create_contingency_plan(self):
        """응급 계획 및 위험 대응"""
        contingency = {
            "title": "판매 목표 미달 시 대응 계획",

            "scenarios": [
                {
                    "scenario": "Month 1에 목표의 50% 이하 달성",
                    "probability": "low",
                    "triggers": [
                        "30일차 누적 판매 < 750부",
                        "총 매출 < 7,500,000원"
                    ],
                    "response_actions": [
                        "1. 긴급 광고 예산 추가 (100K → 200K/일)",
                        "2. 인플루언서 추가 섭외 (3-5명)",
                        "3. 프로모션 강화 (6,900원 → 5,900원 한시적)",
                        "4. 보도자료 재배포"
                    ],
                    "timeline": "즉시"
                },
                {
                    "scenario": "플랫폼 승인 지연 (3주 이상)",
                    "probability": "medium",
                    "triggers": [
                        "한 채널 이상 승인 보류",
                        "고객 지원팀 연락 불통"
                    ],
                    "response_actions": [
                        "1. 플랫폼별 고객센터 직접 연락",
                        "2. 대체 채널 모색 (교보 vs 리디 선택)",
                        "3. 직판 채널 강화 (웹사이트)",
                        "4. 메타버스/NFT 플랫폼 검토"
                    ],
                    "timeline": "3-5일"
                },
                {
                    "scenario": "광고 ROI 부진 (200% 미만)",
                    "probability": "medium",
                    "triggers": [
                        "CPC > 2,000원",
                        "전환율 < 1%"
                    ],
                    "response_actions": [
                        "1. 광고 크리에이티브 교체",
                        "2. 타겟팅 재조정",
                        "3. 채널 전환 (Google → Facebook)",
                        "4. 인플루언서 마케팅 비중 확대"
                    ],
                    "timeline": "즉시"
                }
            ]
        }

        return contingency

    def run(self):
        """판매 목표 시스템 실행"""
        print("\n" + "="*60)
        print("🎯 판매 목표 설정 시스템")
        print("="*60)

        # 1. 분기별 목표
        quarterly = self.create_quarterly_targets()
        with open(self.output_dir / "quarterly_targets.json", "w", encoding="utf-8") as f:
            json.dump(quarterly, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 분기별 목표 생성")
        print(f"   Q1 목표: {quarterly['q1_targets']['target_units']:,}부 / {quarterly['q1_targets']['target_revenue']:,}원")
        print(f"   연간 목표: {quarterly['annual_total']['target_units']:,}부 / {quarterly['annual_total']['target_revenue']:,}원")

        # 2. KPI 대시보드
        kpi = self.create_kpi_dashboard()
        with open(self.output_dir / "kpi_dashboard.json", "w", encoding="utf-8") as f:
            json.dump(kpi, f, ensure_ascii=False, indent=2)
        print(f"\n✅ KPI 대시보드 생성")
        print(f"   기본 KPI: {len(kpi['base_kpis'])}개")
        print(f"   부차 KPI: {len(kpi['secondary_kpis'])}개")

        # 3. 마일스톤
        milestones = self.create_milestone_tracking()
        with open(self.output_dir / "milestones.json", "w", encoding="utf-8") as f:
            json.dump(milestones, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 마일스톤 추적 생성")
        print(f"   주요 마일스톤: {len(milestones['critical_milestones'])}개")
        print(f"   프로모션 이벤트: {len(milestones['promotional_milestones'])}개")

        # 4. 응급 계획
        contingency = self.create_contingency_plan()
        with open(self.output_dir / "contingency_plan.json", "w", encoding="utf-8") as f:
            json.dump(contingency, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 위험 대응 계획 생성")
        print(f"   위험 시나리오: {len(contingency['scenarios'])}개")

        print("\n" + "="*60)
        print("📋 판매 목표 요약")
        print("="*60)

        print(f"""
🎯 분기별 목표 (Q1)
   ├─ 목표 판매: {quarterly['q1_targets']['target_units']:,}부
   ├─ 목표 매출: {quarterly['q1_targets']['target_revenue']:,}원 (순이익 {quarterly['q1_targets']['net_revenue']:,}원)
   └─ 월별 분해:
       Month 1: 1,500부 / 14,850,000원
       Month 2: 2,000부 / 20,000,000원
       Month 3: 1,500부 / 14,650,000원

📈 연간 목표
   ├─ 목표 판매: {quarterly['annual_total']['target_units']:,}부
   ├─ 목표 매출: {quarterly['annual_total']['target_revenue']:,}원
   ├─ 순이익: {quarterly['annual_total']['net_revenue']:,}원
   └─ 평균 판매가: {quarterly['annual_total']['average_selling_price']:,.0f}원

⭐ 주요 마일스톤
   ├─ Day 7: 공식 출시
   ├─ Day 14: 100만원 달성
   ├─ Day 45: 1,000만원 달성
   └─ Day 90: 5,000부 판매

🚨 위험 대응
   ├─ 판매 부진 시 대응책 준비
   ├─ 플랫폼 승인 지연 시 대체안
   └─ 광고 ROI 부진 시 전환 전략
""")

        print("="*60)
        print("✨ 판매 목표 설정 완료!")
        print("="*60)


if __name__ == "__main__":
    agent = SalesTargetAgent()
    agent.run()
