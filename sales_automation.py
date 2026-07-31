#!/usr/bin/env python3
"""
《부적을 태우고 데이터를 켜다》 판매 자동화 에이전트
Claude Code 기반 완전 자동화 시스템
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any

class BookSalesAutomationAgent:
    """책 판매 자동화 에이전트"""

    def __init__(self):
        self.project_root = Path("/home/user/jamagong")
        self.dist_dir = self.project_root / "ebook" / "dist"
        self.output_dir = self.project_root / "automation_output"
        self.output_dir.mkdir(exist_ok=True)

        # 책 정보
        self.book_info = {
            "title_ko": "부적을 태우고 데이터를 켜다",
            "title_en": "Turn Off Rumors, Turn On Data",
            "subtitle": "생년월일시 오행 분석으로 만나는 전국 사찰 매칭의 과학",
            "author": "제운 박충호 (잼공 연구소)",
            "publisher": "잼공 연구소 · 잼공인연사찰",
            "isbn": "TBD",
            "pages": 300,
            "publication_date": "2026-08-01",
            "description_ko": """사주 좋다더라만 해줬던 세상과의 결별.
당신의 오행 분포와 전국 사찰의 성향을 겹쳐 3분 만에 인연사찰을 찾는 '과학의 기술'

- 5대 특허 기술 + 17,497곳 사찰 DB
- 검증 가능한 오행 분석 체계
- 데이터로 근거하는 개운법""",
        }

        # 가격 전략
        self.pricing = {
            "base_price": 9900,
            "promo_price": 6900,
            "promo_duration_days": 14,
            "premium_price": 14900,
            "price_increment_per_sale": 1000,
            "max_price": 25000,
        }

        # 판매 채널
        self.channels = {
            "kyobo": {"name": "교보문고", "url": "https://digital.kyobo.co.kr", "commission": 0.30},
            "ridi": {"name": "리디북스", "url": "https://ridibooks.com", "commission": 0.30},
            "yes24": {"name": "YES24", "url": "https://yes24.com", "commission": 0.30},
            "aladin": {"name": "알라딘", "url": "https://aladin.co.kr", "commission": 0.30},
        }

        # 현황 추적
        self.metrics = {
            "start_time": datetime.now(),
            "total_sales": 0,
            "total_revenue": 0,
            "channel_sales": {ch: 0 for ch in self.channels},
            "channel_revenue": {ch: 0 for ch in self.channels},
        }

    def phase1_book_metadata(self):
        """Phase 1: 책 메타데이터 자동 구성"""
        print("\n" + "="*60)
        print("📋 Phase 1: 책 메타데이터 자동 구성")
        print("="*60)

        metadata = {
            "korean": {
                "title": self.book_info["title_ko"],
                "subtitle": self.book_info["subtitle"],
                "author": self.book_info["author"],
                "publisher": self.book_info["publisher"],
                "description": self.book_info["description_ko"],
                "keywords": ["사주", "오행", "기도", "사찰", "데이터", "매칭", "인연", "개운"],
                "category": "종교/영성 > 동양철학",
                "price": self.pricing["base_price"],
                "promo_price": self.pricing["promo_price"],
            },
            "english": {
                "title": self.book_info["title_en"],
                "subtitle": self.book_info["subtitle"],
                "author": self.book_info["author"],
                "publisher": self.book_info["publisher"],
                "description": "Find your temple destiny through data-driven analysis of the Five Elements (木火土金水)",
                "keywords": ["fortune", "temple", "data science", "east asian philosophy", "matching"],
                "category": "Religion & Spirituality > Eastern Philosophy",
                "price": self.pricing["base_price"],
            }
        }

        # 메타데이터 저장
        with open(self.output_dir / "book_metadata.json", "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)

        print("✅ 메타데이터 생성 완료")
        print(f"   파일: {self.output_dir / 'book_metadata.json'}")
        return metadata

    def phase2_platform_registration(self):
        """Phase 2: 플랫폼 자동 등록 (시뮬레이션)"""
        print("\n" + "="*60)
        print("🌐 Phase 2: 플랫폼 자동 등록")
        print("="*60)

        registration_plan = {
            "kyobo": {
                "status": "준비됨",
                "steps": [
                    "1. 셀프 퍼블리싱 계정 로그인",
                    "2. 신규 도서 등록 폼 접근",
                    "3. ISBN 등록 (미지정 시 발급)",
                    "4. 표지 이미지 업로드 (cover.png)",
                    "5. 메타데이터 입력 (title, subtitle, description)",
                    "6. 가격 설정 (9,900원 + 프로모 6,900원 2주)",
                    "7. EPUB 파일 업로드 (소문을끄고데이터를켜다.epub)",
                    "8. 판매 승인 대기",
                ],
                "files_required": [
                    "cover.png",
                    "소문을끄고데이터를켜다.epub",
                    "metadata.json"
                ]
            },
            "ridi": {
                "status": "준비됨",
                "steps": [
                    "1. 리디 셀프 퍼블리싱 접근",
                    "2. 도서 등록 시작",
                    "3. 표지 (cover.png) 업로드",
                    "4. 메타데이터 및 기본정보 입력",
                    "5. 가격 및 프로모션 설정",
                    "6. EPUB 업로드",
                    "7. 구독 서비스 자동 연계",
                ]
            },
            "yes24": {
                "status": "준비됨",
                "steps": [
                    "1. YES24 이북 저자 등록",
                    "2. 신규 도서 추가",
                    "3. ISBN/메타데이터 입력",
                    "4. 표지 업로드",
                    "5. EPUB 파일 제출",
                    "6. 리뷰 및 승인 대기",
                ]
            }
        }

        # 등록 계획 저장
        with open(self.output_dir / "platform_registration_plan.json", "w", encoding="utf-8") as f:
            json.dump(registration_plan, f, ensure_ascii=False, indent=2)

        print("✅ 플랫폼 등록 계획 작성 완료")
        print(f"   파일: {self.output_dir / 'platform_registration_plan.json'}")
        for platform, info in registration_plan.items():
            print(f"\n   📱 {self.channels[platform]['name']}")
            print(f"      상태: {info['status']}")
            print(f"      단계: {len(info['steps'])}가지")

        return registration_plan

    def phase3_content_strategy(self):
        """Phase 3: SNS/마케팅 콘텐츠 자동 생성"""
        print("\n" + "="*60)
        print("📝 Phase 3: SNS/마케팅 콘텐츠 전략")
        print("="*60)

        content_strategy = {
            "week_1": {
                "theme": "론칭 준비 & 기대감 조성",
                "posts": [
                    {
                        "platform": ["instagram", "facebook"],
                        "type": "teaser",
                        "content": "300억 원 규모, 전국 17,497곳 사찰 DB가 담긴 책이 나옵니다. '좋다더라'에서 벗어나 데이터로 당신의 인연사찰을 찾아보세요.",
                        "hashtags": ["#부적을태우고데이터를켜다", "#데이터기반사주", "#인연사찰"],
                    },
                    {
                        "platform": ["twitter"],
                        "type": "snippet",
                        "content": "오행이 미신? 아니다. 오행은 관계의 언어다. 木火土金水의 균형으로 당신의 기도 도량을 찾는 '과학의 기술'",
                    }
                ]
            },
            "week_2": {
                "theme": "론칭 + 초기 프로모",
                "posts": [
                    {
                        "platform": ["all"],
                        "type": "announcement",
                        "content": "🎉 출시 기념: 첫 2주 한정 6,900원 (정가 9,900원) 📖 지금 구매: [링크]",
                        "visual": "cover.png",
                    },
                    {
                        "platform": ["instagram"],
                        "type": "carousel",
                        "content": "책의 5가지 핵심 내용을 슬라이드로 설명",
                        "count": 5
                    }
                ]
            },
            "week_3_4": {
                "theme": "리뷰/입소문 활용",
                "posts": [
                    {
                        "platform": ["all"],
                        "type": "review_highlight",
                        "content": "구매자 리뷰: '처음으로 사주가 과학처럼 느껴졌어요'",
                    },
                    {
                        "platform": ["youtube"],
                        "type": "explainer_video",
                        "content": "오행의 5대 특허 기술 설명 (5분)",
                    }
                ]
            }
        }

        # 콘텐츠 전략 저장
        with open(self.output_dir / "content_strategy.json", "w", encoding="utf-8") as f:
            json.dump(content_strategy, f, ensure_ascii=False, indent=2)

        print("✅ 콘텐츠 전략 작성 완료")
        print(f"   파일: {self.output_dir / 'content_strategy.json'}")
        print(f"   기간: 4주 / 포스트 수: {sum(len(w.get('posts', [])) for w in content_strategy.values())}개")

        return content_strategy

    def phase4_advertising_plan(self):
        """Phase 4: 광고 자동화 계획"""
        print("\n" + "="*60)
        print("📊 Phase 4: 광고 자동화 계획")
        print("="*60)

        ad_plan = {
            "google_ads": {
                "budget_per_day": 50000,  # 50,000원/일
                "keywords": [
                    "사주 오행 분석",
                    "인연사찰 찾기",
                    "개인화 기도 도량",
                    "데이터 기반 사주",
                    "전국 사찰 DB",
                ],
                "landing_page": "https://jamgong-inyeonsachal.vercel.app",
                "daily_budget_limit": 50000,
            },
            "facebook_instagram": {
                "budget_per_day": 30000,
                "target_audience": {
                    "age": "35-65",
                    "interests": ["spirituality", "self-improvement", "fortune", "temples"],
                    "location": "South Korea",
                },
                "creative_types": ["image", "carousel", "video"],
            },
            "conversion_tracking": {
                "events": [
                    "page_view",
                    "add_to_cart",
                    "purchase",
                    "web_app_visit"  # jamgong-inyeonsachal 방문
                ],
                "pixel_id": "TBD",
            }
        }

        # 광고 계획 저장
        with open(self.output_dir / "advertising_plan.json", "w", encoding="utf-8") as f:
            json.dump(ad_plan, f, ensure_ascii=False, indent=2)

        print("✅ 광고 계획 작성 완료")
        print(f"   파일: {self.output_dir / 'advertising_plan.json'}")
        print(f"   일일 예산: {ad_plan['google_ads']['budget_per_day']:,}원 (Google Ads)")
        print(f"   일일 예산: {ad_plan['facebook_instagram']['budget_per_day']:,}원 (Facebook/Instagram)")

        return ad_plan

    def generate_execution_report(self):
        """최종 실행 리포트 생성"""
        print("\n" + "="*60)
        print("📄 최종 실행 리포트 생성")
        print("="*60)

        report = {
            "title": "《부적을 태우고 데이터를 켜다》 판매 자동화 실행 계획",
            "generated_at": datetime.now().isoformat(),
            "project_root": str(self.project_root),

            "book_info": self.book_info,
            "pricing_strategy": self.pricing,

            "execution_phases": {
                "phase_1": {
                    "name": "메타데이터 구성",
                    "duration": "1일",
                    "status": "완료",
                    "output": "book_metadata.json"
                },
                "phase_2": {
                    "name": "플랫폼 등록",
                    "duration": "3-5일",
                    "status": "준비됨",
                    "channels": list(self.channels.keys()),
                    "output": "platform_registration_plan.json"
                },
                "phase_3": {
                    "name": "SNS 콘텐츠 배포",
                    "duration": "4주 진행",
                    "status": "준비됨",
                    "output": "content_strategy.json"
                },
                "phase_4": {
                    "name": "광고 자동화",
                    "duration": "4주 진행",
                    "status": "준비됨",
                    "output": "advertising_plan.json"
                }
            },

            "financial_projections": {
                "scenario_conservative": {
                    "description": "보수적 시나리오 (월 300부 판매)",
                    "units_month_1": 300,
                    "units_month_2": 500,
                    "units_month_3": 800,
                    "revenue_month_1": 300 * 9900,
                    "revenue_month_3_cumulative": (300 + 500 + 800) * 9900,
                },
                "scenario_optimistic": {
                    "description": "낙관적 시나리오 (월 1,000부 판매)",
                    "units_month_1": 1000,
                    "units_month_2": 1500,
                    "units_month_3": 2000,
                    "revenue_month_1": 1000 * 9900,
                    "revenue_month_3_cumulative": (1000 + 1500 + 2000) * 9900,
                }
            },

            "risks_and_mitigations": [
                {
                    "risk": "플랫폼 승인 지연",
                    "mitigation": "사전에 모든 메타데이터 완벽 준비, 고객센터 사전 연락"
                },
                {
                    "risk": "낮은 초기 판매량",
                    "mitigation": "인플루언서 협력, 초기 프로모션 강화"
                },
                {
                    "risk": "광고 ROI 부진",
                    "mitigation": "A/B 테스트를 통한 지속적 최적화"
                }
            ],

            "next_steps": [
                "1. 각 플랫폼별 셀프 퍼블리싱 계정 확인/준비",
                "2. ISBN 발급 (미지정 시)",
                "3. 플랫폼별 등록 양식 작성",
                "4. SNS 계정 및 광고 계정 준비",
                "5. 일일 모니터링 & 리포트 시작"
            ]
        }

        # 리포트 저장
        report_path = self.output_dir / "execution_report.json"
        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        print("✅ 최종 실행 리포트 생성 완료")
        print(f"   파일: {report_path}")

        return report

    def run(self):
        """전체 자동화 실행"""
        print("\n" + "🚀 " * 20)
        print("《부적을 태우고 데이터를 켜다》 판매 자동화 에이전트 시작")
        print("🚀 " * 20)

        # 모든 Phase 실행
        self.phase1_book_metadata()
        self.phase2_platform_registration()
        self.phase3_content_strategy()
        self.phase4_advertising_plan()
        self.generate_execution_report()

        print("\n" + "="*60)
        print("✨ 모든 자동화 단계 완료!")
        print("="*60)
        print(f"\n📂 생성된 파일 위치: {self.output_dir}")
        print("\n생성된 파일:")
        for file in sorted(self.output_dir.glob("*.json")):
            size = file.stat().st_size / 1024
            print(f"   ✅ {file.name} ({size:.1f} KB)")

        print("\n" + "="*60)
        print("📋 다음 단계:")
        print("="*60)
        print("1. 각 JSON 파일을 검토하고 필요시 조정")
        print("2. 플랫폼별 계정 정보 준비")
        print("3. 실제 플랫폼 등록 시작")
        print("4. 일일 모니터링 대시보드 활성화")
        print("="*60 + "\n")


if __name__ == "__main__":
    agent = BookSalesAutomationAgent()
    agent.run()
